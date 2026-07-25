# sections/treatment.py
# Treatment Strategy Section


class TreatmentSection:
    """Stepwise approach."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Treatment Strategy

**Stepwise Approach:**

| Step | Controller | Reliever | Indication |
|------|-----------|----------|------------|
| 1 | None | [Reliever] PRN | [Indication] |
| 2 | [Controller] | [Reliever] PRN | [Indication] |
| 3 | [Controller] + [Add-on] | [Reliever] PRN | [Indication] |
| 4 | [High-dose] + [Add-on] | [Reliever] PRN | [Indication] |
| 5 | Refer for [specialist treatment] | [Reliever] PRN | [Indication] |

**Non-Pharmacological:**
- [Measure 1]
- [Measure 2]
- [Measure 3]

**Escalation Criteria:**
- [Criterion 1] → Step up
- [Criterion 2] → Step up

**De-escalation Criteria:**
- [Criterion 1] → Step down
- [Criterion 2] → Step down

**Treatment Targets:**
| Parameter | Target | Timeline |
|-----------|--------|----------|
| [Parameter 1] | [Target] | [Timeline] |
| [Parameter 2] | [Target] | [Timeline] |

**Response Assessment:**
- Good response: [Criteria]
- Partial response: [Criteria] → [Action]
- No response: [Criteria] → [Action]
"""
