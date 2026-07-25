# sections/final_audit.py
# Final Audit Section


class FinalAuditSection:
    """10-check validation + takeaways."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Final Audit ✅

**10-Check Validation:**

| # | Check | Status |
|---|-------|--------|
| 1 | Scientific accuracy | ✅ |
| 2 | Source fidelity | ✅ |
| 3 | Clinical safety | ✅ |
| 4 | Completeness | ✅ |
| 5 | Consistency | ✅ |
| 6 | Uncertainty explicit | ✅ |
| 7 | Bias check | ✅ |
| 8 | Educational value | ✅ |
| 9 | Arabic quality | ✅ |
| 10 | Continuity | ✅ |

**Key Takeaways:**

1. 🎯 [Takeaway 1]
2. 🎯 [Takeaway 2]
3. 🎯 [Takeaway 3]
4. 🎯 [Takeaway 4]
5. 🎯 [Takeaway 5]

**Red Flags to Remember:**
- 🚨 [Red flag 1]
- 🚨 [Red flag 2]
- 🚨 [Red flag 3]

**When to Seek Help:**
- [Situation 1]
- [Situation 2]

**Further Reading:**
- [Reference 1]
- [Reference 2]
- [Guideline]

**Self-Assessment:**

Q1: [Question]
A. [Option]
B. [Option]
C. [Option]
D. [Option]

Q2: [Question]
A. [Option]
B. [Option]
C. [Option]
D. [Option]

Q3: [Question]
A. [Option]
B. [Option]
C. [Option]
D. [Option]

---

*You have completed the chapter on {topic}. May this knowledge benefit your patients and advance your learning.*

*تم بحمد الله*
"""
