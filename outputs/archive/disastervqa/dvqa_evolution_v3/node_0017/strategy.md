Prioritize retaining actionable disaster-related evidence (hazards, obstructions) using exponential recency decay-weighted scoring. Apply:  
1. Structured compression ([ID]: {object}:{state}) to reduce verbosity  
2. Event aggregation (e.g., repeated fires→{fires:high})  
3. Temporal decay (λ=0.05/hour) to deprioritize older non-critical details  
4. Buffer preservation (10%) for urgent updates during 512-token overflow  
Discard purely descriptive/aesthetic content. Maintain validity via citation checks and conflict resolution.
