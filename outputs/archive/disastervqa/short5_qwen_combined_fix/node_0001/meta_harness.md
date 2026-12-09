**Meta Harness:**
Improve the memory strategy by ensuring critical visual details (e.g., disaster types, obstructions, materials) are explicitly extracted and retained per photo, even when initial descriptions lack specificity. Prioritize storing structured summaries that directly answer potential questions during evaluation. Limit verbose contextual additions unless necessary.

**Memory Strategy:**
For each photo, generate a concise summary containing **all key elements relevant to possible downstream queries**, including disaster type, location, objects (vehicles, trees, buildings), conditions (flooded, collapsed, burning), and hazards (downed wires, debris). Store only summaries that unambiguously address at least one potential question. Retain multi-line entries if needed but compress redundancies.

**Evaluation Log Metrics:**  
Track accuracy, citation validity, and token efficiency separately for clarity. Use weighted scoring to penalize missing citations more heavily than token overflows.
