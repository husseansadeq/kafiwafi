# modes/comparison.py
# Comparison Mode

from typing import Dict, List


class Comparison:
    """Side-by-side disease comparison."""
    
    def __init__(self, client):
        self.client = client
    
    def generate(self, topic_a: str, topic_b: str) -> Dict:
        sections = {}
        
        sections["opening_protocol"] = f"⚖️ Comparison: {topic_a} vs {topic_b}"
        sections["similarities"] = self._generate_similarities(topic_a, topic_b)
        sections["differences"] = self._generate_differences(topic_a, topic_b)
        sections["discriminating_features"] = self._generate_discriminators(topic_a, topic_b)
        sections["decision_implications"] = self._generate_decisions(topic_a, topic_b)
        
        return {
            "topics": [topic_a, topic_b],
            "mode": "comparison",
            "sections": sections
        }
    
    def _generate_similarities(self, a: str, b: str) -> str:
        prompt = f"Clinical similarities between {a} and {b}: presentation, risk factors, pathophysiology."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_differences(self, a: str, b: str) -> str:
        prompt = f"Key differences between {a} and {b}: epidemiology, prognosis, treatment response."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_discriminators(self, a: str, b: str) -> str:
        prompt = f"""
Discriminating features (table format):
| Feature | {a} | {b} |
|---------|-----|-----|
| Age | ... | ... |
| Sex | ... | ... |
| Key symptom | ... | ... |
| Key sign | ... | ... |
| Diagnostic test | ... | ... |
| Treatment response | ... | ... |
"""
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_decisions(self, a: str, b: str) -> str:
        prompt = f"Clinical decision implications: when to suspect {a} vs {b}, diagnostic approach, treatment selection."
        return self.client.generate(prompt, max_tokens=300)
