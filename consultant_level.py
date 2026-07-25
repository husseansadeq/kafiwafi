# modes/consultant_level.py
# Consultant Level Mode

from typing import Dict


class ConsultantLevel:
    """Controversies + edge cases + expert reasoning."""
    
    def __init__(self, client):
        self.client = client
    
    def generate(self, topic: str) -> Dict:
        sections = {}
        
        sections["opening_protocol"] = self._generate_header(topic)
        sections["controversies"] = self._generate_controversies(topic)
        sections["competing_guidelines"] = self._generate_guidelines(topic)
        sections["edge_cases"] = self._generate_edge_cases(topic)
        sections["multi_morbidity"] = self._generate_multi_morbidity(topic)
        sections["evidence_limitations"] = self._generate_limitations(topic)
        sections["expert_reasoning"] = self._generate_reasoning(topic)
        sections["final_audit"] = self._generate_audit(topic)
        
        return {
            "topic": topic,
            "mode": "consultant_level",
            "sections": sections
        }
    
    def _generate_header(self, topic: str) -> str:
        return self.client.generate(f"Consultant-level overview of {topic}.", max_tokens=150)
    
    def _generate_controversies(self, topic: str) -> str:
        prompt = f"""
Active controversies in {topic} management:
- Areas of disagreement
- Evidence for each side
- Expert opinion variations
- How you approach them
"""
        return self.client.generate(prompt, max_tokens=600)
    
    def _generate_guidelines(self, topic: str) -> str:
        prompt = f"""
Competing guidelines for {topic}:
- ACC/AHA vs ESC/ESH (or relevant)
- Where they agree
- Where they disagree
- Your institutional preference
"""
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_edge_cases(self, topic: str) -> str:
        prompt = f"""
Edge cases in {topic}:
- Atypical presentations
- Diagnostic dilemmas
- Treatment failures
- When guidelines don't apply
"""
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_multi_morbidity(self, topic: str) -> str:
        prompt = f"""
{topic} in multi-morbid patients:
- Drug interactions
- Competing priorities
- Frailty considerations
- Shared decision-making
"""
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_limitations(self, topic: str) -> str:
        prompt = f"""
Evidence limitations in {topic}:
- Underrepresented populations
- Short follow-up
- Industry funding
- Publication bias
"""
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_reasoning(self, topic: str) -> str:
        prompt = f"""
Expert reasoning framework for {topic}:
- How you think through complex cases
- Heuristics vs algorithms
- When to deviate from guidelines
- Teaching points for trainees
"""
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_audit(self, topic: str) -> str:
        return self.client.generate(f"Consultant pearls for {topic} (3 bullets).", max_tokens=150)
