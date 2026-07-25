# sections/evidence.py
# Evidence & Guidelines Section


class EvidenceSection:
    """Guidelines, trials, controversies."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Evidence & Guidelines

**Major Guidelines:**

| Guideline | Year | Key Recommendation | Evidence Grade |
|-----------|------|-------------------|----------------|
| [Guideline 1] | [Year] | [Recommendation] | [Grade] |
| [Guideline 2] | [Year] | [Recommendation] | [Grade] |

**Landmark Trials:**

| Trial | Year | N | Primary Outcome | Key Finding | NNT |
|-------|------|---|-----------------|-------------|-----|
| [Trial 1] | [Year] | [N] | [Outcome] | [Finding] | [NNT] |
| [Trial 2] | [Year] | [N] | [Outcome] | [Finding] | [NNT] |

**Meta-Analyses:**
- [Meta-analysis 1]: [Finding]
- [Meta-analysis 2]: [Finding]

**Areas of Controversy:**
1. **[Topic 1]**
   - Side A: [Argument]
   - Side B: [Argument]
   - Current consensus: [Position]

2. **[Topic 2]**
   - Side A: [Argument]
   - Side B: [Argument]
   - Current consensus: [Position]

**Evidence Gaps:**
- [Gap 1] → Ongoing research
- [Gap 2] → Need for trials
"""
