# modes/board_review.py
# Board Review Mode

from typing import Dict, List


class BoardReview:
    """High-yield + MCQs + memory anchors."""
    
    def __init__(self, client):
        self.client = client
    
    def generate(self, topic: str) -> Dict:
        """Generate board-focused content."""
        
        sections = {}
        
        sections["opening_protocol"] = self._generate_header(topic)
        sections["high_yield"] = self._generate_high_yield(topic)
        sections["exam_traps"] = self._generate_exam_traps(topic)
        sections["mcqs"] = self._generate_mcqs(topic)
        sections["one_liners"] = self._generate_one_liners(topic)
        sections["memory_anchors"] = self._generate_memory_anchors(topic)
        sections["final_audit"] = self._generate_audit(topic)
        
        return {
            "topic": topic,
            "mode": "board_review",
            "sections": sections
        }
    
    def _generate_header(self, topic: str) -> str:
        prompt = f"Board review header for {topic}."
        return self.client.generate(prompt, max_tokens=100)
    
    def _generate_high_yield(self, topic: str) -> str:
        prompt = f"""
High-yield facts for {topic} (board exam):
- 10 bullet points
- Focus on what is tested
- Include numbers and percentages
- Discriminators between similar conditions
"""
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_exam_traps(self, topic: str) -> str:
        prompt = f"""
Common exam traps for {topic}:
- 5 common mistakes
- Why students get them wrong
- Correct approach
"""
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_mcqs(self, topic: str) -> List[Dict]:
        prompt = f"""
Generate 3 board-style MCQs for {topic}.

Format:
Q1: [Question]
A. [Option]
B. [Option]
C. [Option]
D. [Option]
Correct: [Letter]
Explanation: [Why correct + why others wrong]

Q2: ...
Q3: ...
"""
        mcq_text = self.client.generate(prompt, max_tokens=800)
        
        # Parse MCQs
        mcqs = []
        # Simple parsing logic here
        return mcqs
    
    def _generate_one_liners(self, topic: str) -> str:
        prompt = f"""
One-liners for rapid recall of {topic}:
- 5 concise statements
- Each captures a key concept
- Memorizable format
"""
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_memory_anchors(self, topic: str) -> str:
        prompt = f"""
Memory anchors for {topic}:
- Mnemonics
- Acronyms
- Visual associations
- Pattern recognition tips
"""
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_audit(self, topic: str) -> str:
        prompt = f"Quick self-check: 3 things you MUST know about {topic}."
        return self.client.generate(prompt, max_tokens=150)
