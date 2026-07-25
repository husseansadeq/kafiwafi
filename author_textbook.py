# modes/author_textbook.py
# Author Textbook Mode

from typing import Dict


class AuthorTextbook:
    """Textbook chapter authoring."""
    
    def __init__(self, client):
        self.client = client
    
    def generate(self, topic: str) -> Dict:
        sections = {}
        
        sections["opening_protocol"] = self._generate_header(topic)
        sections["abstract"] = self._generate_abstract(topic)
        sections["introduction"] = self._generate_intro(topic)
        sections["epidemiology"] = self._generate_epi(topic)
        sections["pathophysiology"] = self._generate_patho(topic)
        sections["clinical_features"] = self._generate_clinical(topic)
        sections["diagnosis"] = self._generate_diagnosis(topic)
        sections["management"] = self._generate_management(topic)
        sections["special_populations"] = self._generate_special(topic)
        sections["prognosis"] = self._generate_prognosis(topic)
        sections["future_directions"] = self._generate_future(topic)
        sections["conclusion"] = self._generate_conclusion(topic)
        sections["references"] = self._generate_references(topic)
        
        return {
            "topic": topic,
            "mode": "author_textbook",
            "sections": sections
        }
    
    def _generate_header(self, topic: str) -> str:
        return f"# {topic}\n\n## A Comprehensive Review"
    
    def _generate_abstract(self, topic: str) -> str:
        prompt = f"200-word structured abstract for {topic} textbook chapter."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_intro(self, topic: str) -> str:
        prompt = f"Introduction to {topic}: historical context, disease burden, chapter overview."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_epi(self, topic: str) -> str:
        prompt = f"Epidemiology of {topic}: global burden, regional variations, trends."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_patho(self, topic: str) -> str:
        prompt = f"Pathophysiology of {topic}: molecular mechanisms, genetic factors, biomarkers."
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_clinical(self, topic: str) -> str:
        prompt = f"Clinical features of {topic}: presentation, phenotypes, severity assessment."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_diagnosis(self, topic: str) -> str:
        prompt = f"Diagnosis of {topic}: criteria, differential, investigations, algorithms."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_management(self, topic: str) -> str:
        prompt = f"Management of {topic}: pharmacological, non-pharmacological, stepwise approach."
        return self.client.generate(prompt, max_tokens=500)
    
    def _generate_special(self, topic: str) -> str:
        prompt = f"{topic} in special populations: pregnancy, pediatrics, elderly, comorbidities."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_prognosis(self, topic: str) -> str:
        prompt = f"Prognosis of {topic}: outcomes, predictors, quality of life."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_future(self, topic: str) -> str:
        prompt = f"Future directions in {topic}: emerging therapies, research frontiers."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_conclusion(self, topic: str) -> str:
        prompt = f"Conclusion summarizing key points about {topic}."
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_references(self, topic: str) -> str:
        prompt = f"10 key references for {topic} (formatted as Vancouver style)."
        return self.client.generate(prompt, max_tokens=400)
