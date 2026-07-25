# modes/patient_education.py
# Patient Education Mode

from typing import Dict


class PatientEducation:
    """Simplified patient-friendly content."""
    
    def __init__(self, client):
        self.client = client
    
    def generate(self, topic: str) -> Dict:
        sections = {}
        
        sections["opening_protocol"] = f"Understanding {topic}"
        sections["what_is_it"] = self._generate_what(topic)
        sections["causes"] = self._generate_causes(topic)
        sections["symptoms"] = self._generate_symptoms(topic)
        sections["when_to_seek_help"] = self._generate_when(topic)
        sections["treatment"] = self._generate_treatment(topic)
        sections["living_with"] = self._generate_living(topic)
        
        return {
            "topic": topic,
            "mode": "patient_education",
            "sections": sections,
            "reading_level": "6th grade"
        }
    
    def _generate_what(self, topic: str) -> str:
        prompt = f"""
Explain {topic} in simple terms:
- What is it? (1-2 sentences)
- Is it common?
- Is it serious?
Use plain language, avoid medical jargon.
"""
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_causes(self, topic: str) -> str:
        prompt = f"What causes {topic}? Explain simply. Mention preventable vs non-preventable."
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_symptoms(self, topic: str) -> str:
        prompt = f"What are the symptoms of {topic}? When should I worry?"
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_when(self, topic: str) -> str:
        prompt = f"When should I see a doctor for {topic}? Emergency vs routine."
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_treatment(self, topic: str) -> str:
        prompt = f"How is {topic} treated? Medicines, lifestyle, what to expect."
        return self.client.generate(prompt, max_tokens=250)
    
    def _generate_living(self, topic: str) -> str:
        prompt = f"Living with {topic}: daily tips, support resources, questions to ask doctor."
        return self.client.generate(prompt, max_tokens=200)
