Improve memory parsing by enforcing stricter semantic validation rules and quantitative detail extraction. Revised components:

1. **Granular Attribute Extraction**: Mandatory fields include `disaster_typ`, `impacted_infra` (array), `spatial_relations` (object), and `quantitative_details`. For example:
   ```json
   "attributes": {
     "disaster_typ": "flood",
     "impacted_infra": ["railway", "power_grid"],
     "spatial_relations": {"near_body_of_water": true, "obstruction_coverage": "50%"},
     "quantitative_details": {"depth": "3ft", "flow_rate": "moderate"}
   }
   ```

2. **Cross-Disaster Consistency Checks**: Add schema validation (e.g., prohibit `vehicle_submerged` if `disaster_typ != flood`). Introduce temporal filters to ignore irrelevant timestamps beyond ±3 days window.

3. **Hierarchical Tagging System**:
   ```python
   # Tags follow format: [priority][category][context]
   tags = ["[urgent][rescue][medical]" , "[secondary][infrastructure][transportation}"]
   ```

4. **Entity-Centric Indexing**: Assign UUIDs to persistent entities (buildings, roads) using `ref:<UUID>` syntax for relational queries.

5. **Dynamic Token Allocation**: Reserve 20% token budget for future expansion while maintaining current ~300 token baseline.

6. **Temporal Decay Mechanism**: Reduce confidence scores of older memories by 10% monthly during storage updates.
