Keep one line per fact: a thing (person, room, piece of furniture, object or device), one attribute of it, and its value, written as "thing | attribute = value | since <received time>". Describe what the photo shows concretely (room, people and what they do or hold, objects and where they are, doors, lights and appliances, readable text).
For each new item, split what it shows into such facts and compare each one with the existing lines about the same thing and attribute:
- Same value (reinforce): update that line, adding the new item id to its sources. Do not add a duplicate line.
- Nothing about it yet (new): add a new line citing the new item.
- Different value and clearly later in time (state change): update the old line to end with "until <received time>", then add a new line with the new value and "since <received time>". Keep both, so the history is preserved.
- Different value at about the same time, or one report is uncertain (conflict): keep the old line and add the new one, both starting with "CONFLICT:".
When the memory would exceed the budget, in this order: merge lines that state the same fact into one line keeping all their sources; shorten wording; then delete facts seen in only one item that are not the current value of anything. Never delete the latest value of a thing, a line that ends a state ("until ..."), or a CONFLICT line.
