# modes/student_resident.py
# Student/Resident Mode

from typing import Dict


class StudentResident:
    """Learning-focused with mechanisms."""
    
    def __init__(self, client):
        self.client = client
    
    def generate(self, topic: str) -> Dict:
        sections = {}
        
        sections["opening_protocol"] = self._generate_header(topic)
        sections["why_learn_this"] = self._generate_why(topic)
        sections["anatomy_review"] = self._generate_anatomy(topic)
        sections["physiology_basics"] = self._generate_physio(topic)
        sections["pathophysiology"] = self._generate_patho(topic)
        sections["clinical_approach"] = self._generate_approach(topic)
        sections["common_mistakes"] = self._generate_mistakes(topic)
        sections["clinical_pearls"] = self._generate_pearls(topic)
        sections["self_assessment"] = self._generate_assessment(topic)
        
        return {
            "topic": topic,
            "mode": "student_resident",
            "sections": sections
        }
    
    def _generate_header(self, topic: str) -> str:
        return f"🎓 Learning Module: {topic}"
    
    def _generate_why(self, topic: str) -> str:
        prompt = f"Why is {topic} important to learn? Clinical relevance, exam frequency, real-world impact."
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_anatomy(self, topic: str) -> str:
        prompt = f"Anatomy review relevant to {topic}: structures, blood supply, innervation."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_physio(self, topic: str) -> str:
        prompt = f"Physiology basics for {topic}: normal function, key concepts, analogies."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_patho(self, topic: str) -> str:
        prompt = f"Pathophysiology of {topic}: step-by-step progression, mechanisms, diagrams in text."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_approach(self, topic: str) -> str:
        prompt = f"Clinical approach to {topic}: history → exam → investigations → diagnosis → management."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_mistakes(self, topic: str) -> str:
        prompt = f"Common mistakes students make with {topic}: why they happen, how to avoid."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_pearls(self, topic: str) -> str:
        prompt = f"Clinical pearls for {topic}: attending wisdom, shortcuts, memory tricks."
        return self.client.generate(prompt, max_tokens=250)
    
    def _generate_assessment(self, topic: str) -> str:
        prompt = f"Self-assessment for {topic}: 3 questions with explanations."
        return self.client.generate(prompt, max_tokens=300)
