# sections/emergency.py
# Emergency Layer Section


class EmergencySection:
    """Life-threatening presentations."""
    
    def __init__(self, language: str = "en"):
        self.language = language
    
    def generate(self, topic: str) -> str:
        return f"""
## Emergency Layer 🚨

**Life-Threatening Complications:**
1. **[Complication 1]**
   - Recognition: [How to identify]
   - Immediate action: [What to do NOW]
   - Time critical: [Within X minutes]

2. **[Complication 2]**
   - Recognition: [How to identify]
   - Immediate action: [What to do NOW]

**ABCDE Approach:**

**A — Airway:**
- Assess: [What to check]
- Intervene: [What to do]
- Red flag: [When to call for help]

**B — Breathing:**
- Assess: [What to check]
- Intervene: [What to do]
- Target: [SpO2, RR goals]

**C — Circulation:**
- Assess: [What to check]
- Intervene: [What to do]
- Target: [BP, perfusion goals]

**D — Disability:**
- Assess: [GCS, focal signs]
- Intervene: [What to do]

**E — Exposure:**
- Assess: [Full examination]
- Intervene: [Temperature control]

**When to Call for Help:**
- [Criterion 1]
- [Criterion 2]
- [Criterion 3]

**ICU Admission Criteria:**
- [Criterion 1]
- [Criterion 2]
"""
