# sections/normal_before_disease.py
# Normal Before Disease Section


class NormalBeforeDiseaseSection:
    """Physiology baseline before pathology."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Normal Before Disease

**Normal Anatomy:**
[Description of normal structure relevant to {topic}]

**Normal Physiology:**
[Description of normal function]

**Key Normal Values:**
| Parameter | Normal Range | Unit |
|-----------|-------------|------|
| [Parameter 1] | X-Y | unit |
| [Parameter 2] | A-B | unit |

**From Normal to Abnormal:**
1. **Normal state:** [Description]
2. **Trigger:** [What initiates change]
3. **Early change:** [Subtle abnormalities]
4. **Established disease:** [{topic} manifestations]

**Why This Matters:**
Understanding normal physiology is essential for recognizing disease and targeting therapy.
"""
