# sections/risk_stratification.py
# Risk Stratification Section


class RiskStratificationSection:
    """Scores, prognostication."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Risk Stratification

**Prognostic Scores:**

| Score | Components | Cutoffs | Interpretation |
|-------|-----------|---------|----------------|
| Score 1 | [Components] | [Cutoffs] | [Interpretation] |
| Score 2 | [Components] | [Cutoffs] | [Interpretation] |

**Risk Categories:**

| Category | Criteria | Management |
|----------|----------|------------|
| Low risk | [Criteria] | [Management] |
| Moderate risk | [Criteria] | [Management] |
| High risk | [Criteria] | [Management] |

**Factors Worsening Prognosis:**
- [Factor 1]
- [Factor 2]
- [Factor 3]

**Protective Factors:**
- [Factor 1]
- [Factor 2]

**When to Escalate Care:**
- [Criterion 1]
- [Criterion 2]
"""
