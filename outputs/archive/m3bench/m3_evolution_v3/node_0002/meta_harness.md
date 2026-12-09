"Optimize memory retention through a **priority-weighted extraction framework**: 
1. **Multi-modal focus**: Extract triples containing *unique objects* (e.g., "vintage typewriter"), *spatial relations* ("centered on shelf"), and *temporal anchors* ("during morning prep"). Abstract generic traits (e.g., "bright lighting").
2. **Hierarchical encoding**: Store concrete facts first (positions, identities), followed by contextual narratives (e.g., "preparing lunch" inferred from "chopping vegetables" + "microwave nearby").
3. **Dynamic pruning**: Evict summaries violating these criteria when exceeding 512 tokens, starting with single-fact entries lacking spatial/temporal ties. Preserve cross-referenced clusters (e.g., "person X interacting with Y at Z timestamp").
4. **Ambiguity resolution**: Flag unresolved references (e.g., "person in black top") but defer disambiguation until query time if possible. Maintain minimal contextual links for potential future clarity."
