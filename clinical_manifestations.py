# sections/clinical_manifestations.py
# Clinical Manifestations Section


class ClinicalManifestationsSection:
    """Symptoms, signs, red flags."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Clinical Manifestations

**Cardinal Symptoms:**
| Symptom | Frequency | Character |
|---------|-----------|-----------|
| Symptom 1 | 80% | [Description] |
| Symptom 2 | 60% | [Description] |
| Symptom 3 | 40% | [Description] |

**Associated Symptoms:**
- Systemic: [Fever, weight loss, etc.]
- Local: [Specific to organ]

**Physical Examination:**
| Sign | Technique | Interpretation |
|------|-----------|----------------|
| Sign 1 | [How to elicit] | [What it means] |
| Sign 2 | [How to elicit] | [What it means] |

**Red Flags** 🚨:
- ⚠️ [Critical sign 1] → Immediate action
- ⚠️ [Critical sign 2] → Urgent evaluation
- ⚠️ [Critical sign 3] → Consider differential

**Variations by Phenotype:**
- Phenotype A: [Specific features]
- Phenotype B: [Specific features]
"""
