# sections/classification.py
# Classification Section


class ClassificationSection:
    """Phenotypes, endotypes, severity grading."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Classification

**By Etiology:**
| Type | Features | Examples |
|------|----------|----------|
| Type 1 | [Features] | [Examples] |
| Type 2 | [Features] | [Examples] |

**By Severity:**
| Grade | Criteria | Management |
|-------|----------|------------|
| Mild | [Criteria] | [Management] |
| Moderate | [Criteria] | [Management] |
| Severe | [Criteria] | [Management] |

**By Phenotype:**
- Phenotype A: [Features]
- Phenotype B: [Features]

**Clinical vs. Pathological:**
- Clinical classification: [Based on presentation]
- Pathological classification: [Based on histology/mechanism]
"""
