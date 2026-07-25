# sections/investigations.py
# Investigations Section


class InvestigationsSection:
    """Labs, imaging, PFTs, diagnostic algorithms."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Investigations

**First-Line Tests:**
| Test | Finding | Interpretation |
|------|---------|----------------|
| Test 1 | [Normal/Abnormal] | [What it means] |
| Test 2 | [Normal/Abnormal] | [What it means] |

**Confirmatory Tests:**
| Test | Finding | Interpretation |
|------|---------|----------------|
| Gold standard | [Finding] | [Interpretation] |

**Monitoring Tests:**
| Test | Frequency | Target |
|------|-----------|--------|
| Test 1 | [Frequency] | [Target range] |

**Diagnostic Algorithm:**
"""
