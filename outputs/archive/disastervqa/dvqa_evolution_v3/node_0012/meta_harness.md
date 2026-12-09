META HARNESS v2:
Implement hierarchical memory management separating short-term (last 3 steps) and long-term storage. Short-term retains full details (max 128 tokens/entry) while long-term uses compressed summaries (<256 total tokens). Prioritize disaster-specific metadata (type+location pairs) and maintain temporal recency bias. During pruning: delete oldest short-term memories first, then compress long-term duplicates (>90% lexical overlap). Include provenance tracking for auditability.

MEMORY STRATEGY REVISION:
Adopt tiered retention system:
Tier 1 (Critical): Must-retain - exact disaster type, geographic coordinates if available, unique identifiers (building names/IDs), confirmed casualties
Tier 2 (High): Event-specific details - infrastructure status (roads/bridges), emergency response presence, observable hazards
Tier 3 (Medium): Environmental context - weather conditions, time-of-day indicators, secondary damage markers
Tier 4 (Low): Repetitive descriptors, aesthetic elements, unverified claims

Token Management Protocol:
1. Pre-compression: Apply TF-IDF filtering removing <5% IDF scores
2. Summary Generation: Use GPT-4 summarizer with custom template:
   "[DISASTER TYPE]: {Location} ({Severity}) - {Key Details}"
3. Post-compression Cache: Store original captions in encrypted storage separate from operational memory

Validation Enhancements:
Implement provenance chaining - require minimum 3 corroborating sources before Tier 1 retention
Create contradiction detection grid comparing:
- Spatial consistency between disaster types
- Temporal progression markers
- Equipment deployment patterns

Pruning Algorithm:
Priority-based eviction queue combining:
- Age decay factor (1/day since capture)
- Query relevance score (from 0.1-1.0)
- Semantic uniqueness measure
Remove lowest-scoring items until token budget met

New Evaluation Dimensions:
Provenance Integrity Score (0-1 scale):
- Deduct 0.1 per unsupported claim without verifiable source
- Bonus +0.05 for proper attribution chains

Temporal Coherence Check:
Maintain chronological order in memory timestamps
Penalty -0.2 if sequence violations exceed 15%

Dynamic Contextualization:
Allow implicit connections between related disasters:
- Same region/affected population groups
- Sequential events showing progression
- Shared emergency responder deployments
