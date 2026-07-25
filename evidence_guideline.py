# modes/evidence_guideline.py
# Evidence Guideline Mode

from typing import Dict


class EvidenceGuideline:
    """Guideline comparison + trial analysis."""
    
    def __init__(self, client):
        self.client = client
    
    def generate(self, topic: str) -> Dict:
        sections = {}
        
        sections["opening_protocol"] = f"📊 Evidence & Guidelines: {topic}"
        sections["guideline_comparison"] = self._generate_comparison(topic)
        sections["agreement"] = self._generate_agreement(topic)
        sections["disagreement"] = self._generate_disagreement(topic)
        sections["trials"] = self._generate_trials(topic)
        sections["controversies"] = self._generate_controversies(topic)
        
        return {
            "topic": topic,
            "mode": "evidence_guideline",
            "sections": sections
        }
    
    def _generate_comparison(self, topic: str) -> str:
        prompt = f"""
Major guidelines for {topic}:
- GINA / GOLD / ACC-AHA / ESC / NICE (relevant ones)
- Year of publication
- Key recommendations
- Grade of evidence
"""
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_agreement(self, topic: str) -> str:
        prompt = f"Areas of agreement between guidelines for {topic}."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_disagreement(self, topic: str) -> str:
        prompt = f"Areas of disagreement between guidelines for {topic}: what differs and why."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_trials(self, topic: str) -> str:
        prompt = f"""
Landmark trials for {topic}:
- Trial name, year, N
- Primary outcome
- Key findings
- Clinical impact
- Limitations
"""
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_controversies(self, topic: str) -> str:
        prompt = f"Active controversies and evidence gaps in {topic} management."
        return self.client.generate(prompt, max_tokens=300)
