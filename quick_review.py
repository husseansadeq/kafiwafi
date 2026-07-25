# modes/quick_review.py
# Quick Review Mode

from typing import Dict, Optional


class QuickReview:
    """Emergency + treatment summary only."""
    
    def __init__(self, client, safety_engine):
        self.client = client
        self.safety_engine = safety_engine
    
    def generate(self, topic: str, source_text: Optional[str] = None) -> Dict:
        """Generate quick review (4 sections)."""
        
        # Safety first
        safety_report = None
        if source_text:
            safety_report = self.safety_engine.analyze(
                text=source_text,
                drugs=[],
                patient_context={}
            )
        
        sections = {}
        
        # Opening Protocol
        sections["opening_protocol"] = self._generate_opening(topic)
        
        # Emergency
        sections["emergency"] = self._generate_emergency(topic, source_text)
        
        # Treatment
        sections["treatment"] = self._generate_treatment(topic, source_text)
        
        # Final Audit
        sections["final_audit"] = self._generate_audit(topic)
        
        return {
            "topic": topic,
            "mode": "quick_review",
            "sections": sections,
            "safety_report": safety_report,
            "generation_time": "fast"
        }
    
    def _generate_opening(self, topic: str) -> str:
        prompt = f"One-paragraph summary of {topic} for quick review."
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_emergency(self, topic: str, source_text: Optional[str]) -> str:
        prompt = f"""
List emergency presentations of {topic}:
- Red flags (bullet points)
- When to call for help
- First 5 minutes of management
"""
        if source_text:
            prompt += f"\nSource: {source_text[:1000]}"
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_treatment(self, topic: str, source_text: Optional[str]) -> str:
        prompt = f"""
Treatment summary for {topic}:
- First-line (drug + dose)
- Second-line
- When to escalate
- Key monitoring
"""
        if source_text:
            prompt += f"\nSource: {source_text[:1000]}"
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_audit(self, topic: str) -> str:
        prompt = f"3 key takeaways for {topic} (bullet points)."
        return self.client.generate(prompt, max_tokens=150)
