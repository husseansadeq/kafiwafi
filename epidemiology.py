# sections/epidemiology.py
# Epidemiology Section


class EpidemiologySection:
    """Global and regional epidemiology."""
    
    def __init__(self, language: str = "en"):
        self.language = language
    
    def generate(self, topic: str) -> str:
        return f"""
## Epidemiology

**Global Burden:**
- Prevalence: X per 100,000
- Incidence: Y per 100,000/year
- Lifetime risk: Z%

**Regional Variations:**
- Highest prevalence: [Region]
- Lowest prevalence: [Region]
- Middle East/GCC: [Specific data]

**Demographics:**
- Age: Peak at [age range]
- Sex: [M:F ratio]
- Ethnicity: [Variations]

**Risk Factors:**
| Risk Factor | Odds Ratio | Population Attributable Risk |
|-------------|-----------|------------------------------|
| Smoking | 3.5 | 25% |
| Family history | 2.8 | 15% |
| [Other] | X.X | XX% |

**Trends:**
- Increasing/decreasing/stable
- Reasons for trend
"""
