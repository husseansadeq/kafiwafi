# sections/board_learning.py
# Board Learning Section


class BoardLearningSection:
    """High-yield + memory anchors."""
    
    def generate(self, topic: str) -> str:
        return f"""
## Board Learning 📝

**High-Yield Facts:**
• [Fact 1] — tested in [X]% of exams
• [Fact 2] — commonly confused with [condition]
• [Fact 3] — board favorite
• [Fact 4] — know the number
• [Fact 5] — know the criteria

**Exam Traps:**

| Trap | Why Wrong | Correct Approach |
|------|-----------|----------------|
| [Trap 1] | [Explanation] | [Correct] |
| [Trap 2] | [Explanation] | [Correct] |

**Memory Anchors:**

🔤 **Mnemonic: [WORD]**
- **W** — [Meaning]
- **O** — [Meaning]
- **R** — [Meaning]
- **D** — [Meaning]

🎯 **One-Liners:**
- "{topic} = [Concise definition]"
- "If [finding], think [diagnosis]"
- "Never [action] in [situation]"

**Discriminators:**

| Feature | {topic} | [Mimic 1] | [Mimic 2] |
|---------|---------|-----------|-----------|
| Key | [Feature] | [Feature] | [Feature] |

**Board-Style Question:**

Q: [Question stem]

A. [Option]
B. [Option]
C. [Option]
D. [Option]

**Correct: [Letter]**

Explanation: [Why correct + why others wrong]
"""
