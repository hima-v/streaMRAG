**Memory Strategy Update:**
Prioritize retaining high-relevance information across events while managing token limits. Implement rules to:
1. **Merge similar entries**: Combine redundant descriptions (e.g., repeated mentions of "storm-affected scenes") into consolidated summaries.
2. **Token-efficient logging**: Use bullet points or key-value pairs instead of full sentences where possible (e.g., `mX [src E#]: Key detail 1; Key detail 2`).
3. **Event-specific focus**: Retain only critical details unique to each event’s context (e.g., distinguishing flood vs. earthquake impacts via specific terms like "submerged vehicles" vs. "collapsed structures").
4. **Dynamic eviction**: Evict older entries *before* hitting the token limit if newer ones add higher relevance to subsequent queries.

**Final Memory Structure Example:**
```
m1 [src E01]: Submerged vehicles, brown floodwater, urban setting  
m2 [src E02]: Minivan in water, buildings/shops, overcast sky  
...  
m9 [src E10]: Auto-rickshaw submerged, flooded road  
```
