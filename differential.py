# sections/differential.py
# Differential Diagnosis Section


class DifferentialSection:
    """DDx with discriminators."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Differential Diagnosis

**Common Mimics:**

| Diagnosis | Distinguishing Feature | Key Test |
|-----------|----------------------|----------|
| [DDx 1] | [Feature] | [Test] |
| [DDx 2] | [Feature] | [Test] |
| [DDx 3] | [Feature] | [Test] |

**Clinical Pearls:**
- If [finding], think [diagnosis]
- If [finding], rule out [serious condition]
- [Age group] + [symptom] = [diagnosis] until proven otherwise

**Discriminators:**

| Feature | {topic} | [DDx 1] | [DDx 2] |
|---------|---------|---------|---------|
| Onset | [Acute/Chronic] | [Acute/Chronic] | [Acute/Chronic] |
| Key symptom | [Symptom] | [Symptom] | [Symptom] |
| Key sign | [Sign] | [Sign] | [Sign] |
| Diagnostic test | [Test] | [Test] | [Test] |
| Response to Rx | [Response] | [Response] | [Response] |

**When to Consider Rare Diagnoses:**
- Atypical presentation
- Treatment failure
- [Specific red flags]
"""
