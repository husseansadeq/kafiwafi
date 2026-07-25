# modes/emergency_icu.py
# Emergency/ICU Mode

from typing import Dict


class EmergencyICU:
    """ABCDE + stabilization + first treatment."""
    
    def __init__(self, client, safety_engine):
        self.client = client
        self.safety_engine = safety_engine
    
    def generate(self, topic: str, source_text: str = "") -> Dict:
        sections = {}
        
        sections["opening_protocol"] = self._generate_alert(topic)
        sections["emergency"] = self._generate_emergency(topic, source_text)
        sections["stabilization"] = self._generate_stabilization(topic)
        sections["first_treatment"] = self._generate_first_treatment(topic)
        sections["escalation"] = self._generate_escalation(topic)
        sections["monitoring"] = self._generate_monitoring(topic)
        sections["disposition"] = self._generate_disposition(topic)
        
        return {
            "topic": topic,
            "mode": "emergency_icu",
            "sections": sections,
            "time_critical": True
        }
    
    def _generate_alert(self, topic: str) -> str:
        return f"🚨 EMERGENCY PROTOCOL: {topic.upper()}"
    
    def _generate_emergency(self, topic: str, source_text: str) -> str:
        prompt = f"""
ABCDE approach for {topic} emergency:
A: Airway — [assessment + intervention]
B: Breathing — [assessment + intervention]
C: Circulation — [assessment + intervention]
D: Disability — [assessment + intervention]
E: Exposure — [assessment + intervention]

Source context: {source_text[:500]}
"""
        return self.client.generate(prompt, max_tokens=600)
    
    def _generate_stabilization(self, topic: str) -> str:
        prompt = f"""
Stabilization priorities for {topic}:
- Immediate life threats
- Reversible causes
- Supportive measures
- When to call for help
"""
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_first_treatment(self, topic: str) -> str:
        prompt = f"""
First-line treatment for {topic} emergency:
- Drug + dose + route
- Timing (within X minutes)
- Monitoring after administration
- Expected response
"""
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_escalation(self, topic: str) -> str:
        prompt = f"""
Escalation criteria for {topic}:
- When first-line fails
- Second-line options
- ICU admission criteria
- When to intubate/transfer
"""
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_monitoring(self, topic: str) -> str:
        prompt = f"""
Monitoring for {topic} emergency:
- Vital signs frequency
- Labs to trend
- Clinical endpoints
- Warning signs of deterioration
"""
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_disposition(self, topic: str) -> str:
        prompt = f"""
Disposition for {topic} emergency:
- ICU vs ward vs discharge
- Follow-up timing
- Patient education
- Return precautions
"""
        return self.client.generate(prompt, max_tokens=300)
