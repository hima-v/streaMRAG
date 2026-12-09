For each incoming evidence item (e.g., video keyframe), extract **structured triples** [(object, relation, context)] prioritizing:  
1. **Causal/action events** (*handing*, *pouring*) creating cross-scene dependencies.  
2. **Distinctive attributes** (e.g., "black glove," "red sweater") and **spatio-temporal anchors** (*near doorway*, *"after 15m"*).  
3. Multi-modal combinations (e.g., *[person], [holding], [remote]* near *[sofa]*).  

Apply **weighted retention rules**:  
- High weight: Rare objects (>1% frequency threshold), recurring themes (*kitchen tools*), and multi-step workflows (*preparing food → placing on counter*).  
- Low weight: Generic descriptions (*white walls*) without contextual ties.  

Use **time-decay scoring**: Recent events retain higher relevance (+20% score/hour), degrading at 1/day. Store all via timestamped tags for retrieval.  

Encode triples in **controlled vocabulary schemas**:  
```json
{
  "relation": {"type": "action/spatial/containment"},
  "attributes": {key: value} // e.g., {"color": "maroon", "material": "wood"}
}
```  

Prune redundancies via hash-check comparisons pre-storage. Compress nouns to semantic IDs (e.g., `wardrobe_1` instead of "large wooden wardrobe") to enforce <512-token limits.
