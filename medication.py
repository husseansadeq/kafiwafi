# sections/medication.py
# Medication Intelligence Section


class MedicationSection:
    """Dosing, adjustments, monitoring."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Medication Intelligence

**Drug Classes:**

| Class | Mechanism | Examples |
|-------|-----------|----------|
| [Class 1] | [Mechanism] | [Examples] |
| [Class 2] | [Mechanism] | [Examples] |

**First-Line:**

| Drug | Dose (Adult) | Dose (Pediatric) | Route | Frequency |
|------|-------------|-----------------|-------|-----------|
| [Drug 1] | X mg | X mg/kg | [Route] | [Frequency] |
| [Drug 2] | Y mg | Y mg/kg | [Route] | [Frequency] |

**Renal Adjustment:**

| eGFR (mL/min) | Adjustment |
|---------------|-----------|
| >60 | No adjustment |
| 30-59 | [Adjustment] |
| 15-29 | [Adjustment] |
| <15 | [Adjustment] |

**Hepatic Adjustment:**
- [Guidance]

**Contraindications:**
- Absolute: [List]
- Relative: [List]

**Monitoring:**

| Parameter | Baseline | Follow-up | Action if Abnormal |
|-----------|----------|-----------|-------------------|
| [Parameter] | [When] | [Frequency] | [Action] |

**Common Adverse Effects:**
| Effect | Frequency | Management |
|--------|-----------|------------|
| [Effect 1] | Common | [Management] |
| [Effect 2] | Uncommon | [Management] |
"""
