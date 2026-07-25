# sections/communication.py
# Communication Section


class CommunicationSection:
    """Patient counseling."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Communication

**Patient Counseling Points:**

1. **Understanding the Diagnosis**
   - "{topic} means..."
   - "It is/is not contagious"
   - "It is/is not curable, but manageable"

2. **Treatment Explanation**
   - "Your treatment includes..."
   - "This medication works by..."
   - "You should expect..."

3. **Lifestyle Modifications**
   - [Modification 1]
   - [Modification 2]

**Shared Decision-Making:**
- Options: [List]
- Pros/Cons: [Discussion]
- Your recommendation: [Reasoning]

**Addressing Concerns:**

| Common Concern | Response |
|----------------|----------|
| "Will I get better?" | [Response] |
| "Are the medications safe?" | [Response] |
| "Can I exercise?" | [Response] |

**Cultural Considerations:**
- [Consideration 1]
- [Consideration 2]

**When to Refer:**
- [Criterion 1]
- [Criterion 2]

**Return Precautions:**
- 🚨 Go to ER if: [Symptoms]
- 📞 Call clinic if: [Symptoms]
- ✅ Follow-up in: [Timeframe]
"""
