# sections/complications.py
# Complications Section


class ComplicationsSection:
    """Short and long term complications."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Complications

**Acute Complications:**

| Complication | Recognition | Prevention | Management |
|--------------|-------------|------------|------------|
| [Comp 1] | [Signs] | [Measures] | [Treatment] |
| [Comp 2] | [Signs] | [Measures] | [Treatment] |

**Chronic Complications:**

| Complication | Timeline | Prevention | Management |
|--------------|----------|------------|------------|
| [Comp 1] | [Timeline] | [Measures] | [Treatment] |
| [Comp 2] | [Timeline] | [Measures] | [Treatment] |

**Organ-Specific:**

| Organ | Complication | Early Sign |
|-------|-------------|------------|
| [Organ 1] | [Comp] | [Sign] |
| [Organ 2] | [Comp] | [Sign] |

**Preventable vs. Non-Preventable:**

✅ **Preventable:**
- [Comp 1] → [Prevention strategy]
- [Comp 2] → [Prevention strategy]

❌ **Non-Preventable:**
- [Comp 3] → [Early detection]
- [Comp 4] → [Management]
"""
