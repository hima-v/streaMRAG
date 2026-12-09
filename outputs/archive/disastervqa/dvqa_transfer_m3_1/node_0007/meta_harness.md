1. **Token Budget Safeguards**  
   - Enforce strict 512-token limit: Evict oldest entries *only* when exceeding budget during insertion. Retain highest-priority fragments even if full.  
   - Add *priority-based pruning*: If budget allows ≤50 tokens free, delete lowest-weighted fragments until sufficient space remains.  

2. **Evidence Integrity Enhancements**  
   - Implement *co-occurrence validation*: Require ≥3 semantically linked fragments before storing complex events (e.g., "floodwater" + "submerged cars" + "emergency vehicles").  
   - Expand *cross-reference checks*: Compare new snippets against existing memories for contradictions (e.g., conflicting timelines or locations).  

3. **Contextual Relevance Optimization**  
   - Add *temporal proximity scoring*: Fragments from same event (same timestamp ±1h) gain +0.3× weight when queried together.  
   - Modify *confidence thresholds*: Lower abstention threshold to C=0.5 for time-critical answers; maintain C=0.6 otherwise.  

4. **Memory Consolidation Protocol**  
   - After every 3 insertions, perform *semantic clustering*: Merge fragments describing similar scenes (e.g., combine duplicate wildfire descriptions).  
   - Apply *decay-resistant tagging*: Attach immutable tags like `CRITICAL` (for high-stakes events) or `RARE` (for unique observations) to prevent accidental deletion.
