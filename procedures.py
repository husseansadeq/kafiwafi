# sections/procedures.py
# Procedures Section


class ProceduresSection:
    """Diagnostic and therapeutic procedures."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Procedures

**Diagnostic Procedures:**

**[Procedure 1]**
- Indication: [When to do]
- Contraindication: [When not to do]
- Step-by-step:
  1. [Step 1]
  2. [Step 2]
  3. [Step 3]
- Complications: [List]
- Post-procedure: [Care]

**Therapeutic Procedures:**

**[Procedure 2]**
- Indication: [When to do]
- Technique: [Description]
- Monitoring: [Parameters]

**Decision Algorithm:**
"""
