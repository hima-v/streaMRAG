"""NLI-guided temporal memory: the hand-designed streaMRAG method (proposal Phase 1), as a fixed baseline.

For every evidence item:
  1. the memory VLM lists the atomic facts the photo shows: (thing, attribute, value, certain?)
  2. each fact is compared with the stored facts about the same thing by an NLI cross-encoder
     (premise = stored fact, hypothesis = new fact; entailment also checked the other way round)
     plus a timestamp gate, giving one of four relations:
       reinforce     entailed by a stored fact (either direction) -> add the item as a source, support + 1
       add           nothing related / neutral          -> new fact line
       state_change  contradicted, clearly later, both certain -> close the old fact's interval ("until t"),
                                                           open a new one ("since t"); history is kept
       conflict      contradicted at about the same time, or one report is uncertain
                                                        -> keep both, both marked CONFLICT and linked
  3. if the memory is over the token budget, facts are evicted in protection order (least protected
     first): non-current one-off facts, other non-current facts, closed history lines, current facts
     seen once, current facts seen repeatedly, and conflicts last. Within a tier the least recently seen go first.

The memory is rendered into the same line format as the memory agent's (MemLine with item sources), so the
fixed answering agent and evaluator treat it exactly like every other method.

Limitation (DisasterVQA): photos come from different tweets, so "road" in two photos is often not the same
physical road; the method assumes items about the same named thing describe the same thing.
"""
from __future__ import annotations

import re
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

from PIL import Image

from streamrag.memory.agent import Memory, MemLine
from streamrag.parsing import parse_json_object
from streamrag.records import write_json

FACT_PROMPT = """List the facts this disaster photo shows, as short (thing, attribute, value) triples.
Use plain, general names for things: scene, road, water, building, house, vehicle, people, rescue workers,
emergency vehicle, power lines, trees, fire, smoke, debris, sky, area. Always include the disaster type as
thing "scene", attribute "disaster type". Prefer facts that someone may later ask about: what is damaged,
blocked, flooded or burning, which vehicles and people are present and what they are doing, the type of area,
counts, and readable text. Do not invent details. Mark "certain": false if the photo does not show it clearly.
{text}
Reply with ONLY a JSON object with at most {max_facts} facts:
{{"facts": [{{"thing": "road", "attribute": "condition", "value": "flooded", "certain": true}}]}}"""

RELATIONS = ("reinforce", "add", "state_change", "conflict")


@dataclass
class Fact:
    thing: str
    attribute: str
    value: str
    item_id: str
    t: float
    time_str: str
    certain: bool = True

    def sentence(self) -> str:
        return f"The {self.thing} {self.attribute} is {self.value}."


@dataclass
class Entry:
    id: str
    thing: str
    attribute: str
    value: str
    since: str
    t_start: float
    t_last: float
    sources: list[str]
    until: str | None = None
    status: str = "active"                         # active | closed | conflict
    support: int = 1
    certain: bool = True
    linked: list[str] = field(default_factory=list)

    def sentence(self) -> str:
        return f"The {self.thing} {self.attribute} is {self.value}."

    def text(self) -> str:
        t = f"{self.thing} | {self.attribute} = {self.value} | since {self.since}"
        if self.until:
            t += f" until {self.until}"
        if self.support > 1:
            t += f" | seen {self.support}x"
        if not self.certain:
            t += " | uncertain"
        if self.status == "conflict":
            t = f"CONFLICT (with {', '.join(self.linked)}): " + t
        return t


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", str(s).lower())).strip()


def parse_facts(raw: str, item: dict, max_facts: int) -> list[Fact]:
    obj = parse_json_object(raw) or {}
    out, seen = [], set()
    for f in (obj.get("facts") or [])[:max_facts]:
        if not isinstance(f, dict):
            continue
        thing, attr, value = (norm(f.get(k, "")) for k in ("thing", "attribute", "value"))
        if not (thing and attr and value) or (thing, attr, value) in seen:
            continue
        seen.add((thing, attr, value))
        certain = f.get("certain", True) not in (False, "false", "no", 0)
        out.append(Fact(thing, attr, value, item["item_id"], float(item.get("t", 0.0)), item["time_str"], certain))
    return out


class NLIMemory:
    """Fact memory updated by NLI relations. `nli` needs .predict(list[(premise, hypothesis)]) -> list[probs]."""

    def __init__(self, budget: int, nli, tau_seconds: float = 1800.0, threshold: float = 0.5):
        self.budget, self.nli, self.tau, self.threshold = budget, nli, tau_seconds, threshold
        self.entries: list[Entry] = []
        self.next_id = 1

    # -------------------------------------------------------------- relation
    def classify(self, fact: Fact) -> tuple[str, Entry | None]:
        cands = [e for e in self.entries if e.status != "closed" and e.thing == fact.thing]
        if not cands:
            return "add", None
        n = len(cands)
        both = self.nli.predict([(e.sentence(), fact.sentence()) for e in cands] +
                                [(fact.sentence(), e.sentence()) for e in cands])
        probs, back = both[:n], both[n:]
        # reinforce if either direction entails ("flooded" vs "completely flooded" is only entailed backwards);
        # an identical statement counts as entailment even if the NLI model hesitates
        ent = [(1.0 if (e.attribute, e.value) == (fact.attribute, fact.value)
                else max(p.get("entailment", 0.0), b.get("entailment", 0.0)), e)
               for e, p, b in zip(cands, probs, back)]
        best_ent = max(ent, key=lambda x: x[0])
        if best_ent[0] >= self.threshold:
            return "reinforce", best_ent[1]
        con = [(p.get("contradiction", 0.0), e) for e, p in zip(cands, probs) if e.attribute == fact.attribute] or \
              [(p.get("contradiction", 0.0), e) for e, p in zip(cands, probs)]
        best_con = max(con, key=lambda x: x[0])
        if best_con[0] >= self.threshold:
            old = best_con[1]
            later = fact.t - old.t_last >= self.tau
            if later and fact.certain and old.certain and old.status == "active":
                return "state_change", old
            return "conflict", old
        return "add", None

    # -------------------------------------------------------------- update
    def _new(self, fact: Fact, **kw) -> Entry:
        e = Entry(f"m{self.next_id}", fact.thing, fact.attribute, fact.value, fact.time_str, fact.t, fact.t,
                  [fact.item_id], certain=fact.certain, **kw)
        self.next_id += 1
        self.entries.append(e)
        return e

    def apply(self, fact: Fact, relation: str, old: Entry | None) -> Entry:
        if relation == "reinforce":
            if fact.item_id not in old.sources:
                old.sources.append(fact.item_id)
                old.support += 1
            old.t_last = max(old.t_last, fact.t)
            old.certain = old.certain or fact.certain
            return old
        if relation == "add":
            return self._new(fact)
        if relation == "state_change":
            old.status, old.until = "closed", fact.time_str
            return self._new(fact, linked=[old.id])
        if relation == "conflict":
            new = self._new(fact, status="conflict", linked=[old.id])
            old.status = "conflict"
            if new.id not in old.linked:
                old.linked.append(new.id)
            return new
        raise ValueError(relation)

    def update(self, facts: list[Fact]) -> list[dict]:
        log = []
        for f in facts:
            rel, old = self.classify(f)
            e = self.apply(f, rel, old)
            log.append({"fact": f"{f.thing} | {f.attribute} = {f.value}", "certain": f.certain,
                        "relation": rel, "entry": e.id, "old": old.id if old else None})
        return log

    # -------------------------------------------------------------- budget
    def tier(self, e: Entry, current: set[str]) -> int:
        """Eviction order: lower tiers go first."""
        if e.status == "conflict":
            return 5
        if e.status == "closed":
            return 2
        if e.id in current:
            return 4 if e.support > 1 else 3
        return 1 if e.support > 1 else 0

    def current_ids(self) -> set[str]:
        """The latest non-closed fact per (thing, attribute): the current state of each tracked thing."""
        latest: dict[tuple, Entry] = {}
        for e in self.entries:
            if e.status != "closed":
                k = (e.thing, e.attribute)
                if k not in latest or e.t_last >= latest[k].t_last:
                    latest[k] = e
        return {e.id for e in latest.values()}

    def memory(self) -> Memory:
        return Memory([MemLine(e.id, e.text(), list(e.sources)) for e in self.entries], self.next_id)

    def enforce_budget(self, item_time: dict[str, str]) -> list[dict]:
        evicted = []
        while self.entries and self.memory().tokens(item_time) > self.budget:
            cur = self.current_ids()
            e = min(self.entries, key=lambda x: (self.tier(x, cur), x.t_last, x.support))
            self.entries.remove(e)
            for o in self.entries:                       # a conflict whose partner is gone is no longer one
                if e.id in o.linked:
                    o.linked.remove(e.id)
                    if o.status == "conflict" and not o.linked:
                        o.status = "active"
            evicted.append({"id": e.id, "tier": self.tier(e, cur), "text": e.text()})
        return evicted


def run_nli_pass(vlm, nli, stream: dict, budget: int, out_dir: Path, progress=print,
                 tau_seconds: float = 1800.0, threshold: float = 0.5, max_facts: int = 6) -> list[dict]:
    """One evidence stream through the NLI-guided memory. Writes snapshots.json and memory_log.json."""
    out_dir.mkdir(parents=True, exist_ok=True)
    mem = NLIMemory(budget, nli, tau_seconds, threshold)
    item_time = {it["item_id"]: it["time_str"] for it in stream["items"]}
    snapshots, logs = [], []
    for k, item in enumerate(stream["items"], 1):
        start = time.time()
        images = []
        for fr in item.get("frames", []):
            with Image.open(fr["path"]) as im:
                images.append(im.convert("RGB"))
        text = (item.get("text") or "").strip()
        prompt = FACT_PROMPT.format(text=f"Accompanying text: {text}" if text else "", max_facts=max_facts)
        raw = vlm.generate(prompt, images=images or None, max_new_tokens=300)
        facts = parse_facts(raw, item, max_facts)
        rel_log = mem.update(facts)
        evicted = mem.enforce_budget(item_time)
        m = mem.memory()
        snap = {"step": item["step"], "tokens": m.tokens(item_time), "lines": [asdict(l) for l in m.lines]}
        snapshots.append(snap)
        logs.append({"step": item["step"], "item_id": item["item_id"], "n_lines": len(m.lines),
                     "tokens": snap["tokens"], "n_facts": len(facts),
                     "relations": {r: sum(x["relation"] == r for x in rel_log) for r in RELATIONS},
                     "updates": rel_log, "evicted": [e["id"] for e in evicted], "evicted_detail": evicted,
                     "fallback": None, "raw": raw, "secs": round(time.time() - start, 2)})
        write_json(out_dir / "snapshots.json", snapshots)
        write_json(out_dir / "memory_log.json", logs)
        rc = logs[-1]["relations"]
        progress(f"NLI step {k}/{len(stream['items'])}: {len(facts)} facts "
                 f"(reinforce {rc['reinforce']}, add {rc['add']}, state change {rc['state_change']}, "
                 f"conflict {rc['conflict']}), {len(evicted)} evicted, {len(m.lines)} lines, "
                 f"{snap['tokens']}/{budget} tokens")
    return snapshots
