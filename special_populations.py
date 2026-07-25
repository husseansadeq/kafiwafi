# sections/special_populations.py
# Special Populations Section


class SpecialPopulationsSection:
    """Pregnancy, elderly, pediatrics."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Special Populations

**Pregnancy 🤰:**
| Trimester | Considerations | Preferred Drugs | Avoid |
|-----------|---------------|-----------------|-------|
| 1st | [Considerations] | [Drugs] | [Drugs] |
| 2nd | [Considerations] | [Drugs] | [Drugs] |
| 3rd | [Considerations] | [Drugs] | [Drugs] |

**Lactation:**
- Safe: [Drugs]
- Avoid: [Drugs]

**Pediatrics 👶:**
| Age Group | Dosing | Special Considerations |
|-----------|--------|----------------------|
| <2 years | [Dosing] | [Considerations] |
| 2-5 years | [Dosing] | [Considerations] |
| 6-12 years | [Dosing] | [Considerations] |
| >12 years | [Dosing] | [Considerations] |

**Elderly (>65) 👴:**
- Dose adjustments: [Guidance]
- Drug interactions: [Common]
- Monitoring: [Parameters]

**Renal Impairment:**
| eGFR | Dose | Interval |
|------|------|----------|
| [Range] | [Dose] | [Interval] |

**Hepatic Impairment:**
- Child-Pugh A: [Adjustment]
- Child-Pugh B: [Adjustment]
- Child-Pugh C: [Adjustment]
"""
