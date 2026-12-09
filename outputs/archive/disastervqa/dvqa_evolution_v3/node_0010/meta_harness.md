META HARNESS V2:
Implement strict token management (512-token hard cap) with phased compression/deletion workflows. Prioritize disaster-specific details using the matrix below:

CRITICAL RANKING SYSTEM:
Tier 1 (Retain): Disaster type + geographic coordinates + unique IDs (vehicles/buildings)
Tier 2 (Condense): Severity levels ("major", "severe")
Tier 3 (Generalize): Environmental patterns ("urban/residential", "forest/wilderness")
Tier 4 (Delete): Redundant observations (<5% overlap), non-actionable descriptors

DELETION PROTOCOL:
1. First-pass: Remove Tier 4 elements
2. Second-pass: Merge Tier 3 descriptions
3. Final: Trim Tier 2 until token limit met
Validate each deletion against query likelihood scores derived from historical QA patterns.

STRUCTURAL CONSTRAINTS:
- Max 4 memory slots per disaster type
- Minimum 2 active disaster types preserved
- Geographic coordinates encoded as "XX°YY'ZZ" format only
- Mandatory metadata tagging: [disaster_type], [location_region]

VALIDATION CHECKS:
Automated quarterly reconciliation between:
a) Current memory content vs original dataset facts
b) Query success rates vs evidence availability
c) Token distribution across tiers

EVOLUTION TRIGGERS:
- New disaster detection (via novel keywords)
- Location adjacency conflicts
- Emerging pattern recognition needs

MEMORY RETENTION ALGORITHM:
def update_memory(new_data):
    compress_to_tier(new_data)  # Apply generalization rules
    tier_specific_prune()        # Remove duplicates
    if exceeds_token_limit():
        delete_lowest_priority()
    reconcile_with_history()     # Validate accuracy
    return trimmed_memory
