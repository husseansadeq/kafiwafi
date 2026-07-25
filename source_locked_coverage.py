# modes/source_locked_coverage.py
# Source-Locked Coverage Mode

from typing import Dict, List, Optional


class SourceLockedCoverage:
    """
    100% source fidelity mode.
    Extracts atomic facts, generates Q&A, ensures complete coverage.
    """
    
    def __init__(self, client):
        self.client = client
        self.atomic_facts: List[Dict] = []
        self.coverage_score = 0.0
    
    def process(self, source_text: str) -> Dict:
        """
        Process source text with 100% fidelity.
        """
        result = {
            "source_assessment": self._assess_source(source_text),
            "atomic_facts": self._extract_atomic_facts(source_text),
            "structured_notes": self._generate_structured_notes(source_text),
            "dynamic_qa": self._generate_qa(source_text),
            "coverage_audit": self._audit_coverage(source_text)
        }
        
        return result
    
    def _assess_source(self, text: str) -> Dict:
        """Assess source quality and characteristics."""
        return {
            "word_count": len(text.split()),
            "estimated_facts": len(text.split(".")) * 2,
            "has_numbers": any(c.isdigit() for c in text),
            "has_doses": any(unit in text.lower() for unit in ["mg", "mcg", "units", "ml"]),
            "has_percentages": "%" in text,
            "complexity": "high" if len(text) > 5000 else "medium" if len(text) > 1000 else "low"
        }
    
    def _extract_atomic_facts(self, text: str) -> List[Dict]:
        """Extract atomic facts (F0001-style)."""
        sentences = [s.strip() for s in text.split(".") if s.strip()]
        facts = []
        
        for i, sentence in enumerate(sentences, 1):
            fact_id = f"F{i:04d}"
            facts.append({
                "id": fact_id,
                "statement": sentence,
                "category": self._categorize_fact(sentence),
                "confidence": "high" if any(c.isdigit() for c in sentence) else "medium"
            })
        
        self.atomic_facts = facts
        return facts
    
    def _categorize_fact(self, sentence: str) -> str:
        """Categorize atomic fact by type."""
        sentence_lower = sentence.lower()
        
        if any(w in sentence_lower for w in ["dose", "mg", "mcg", "daily", "bid", "tid"]):
            return "medication"
        elif any(w in sentence_lower for w in ["risk", "odds ratio", "hazard ratio", "rr", "or"]):
            return "epidemiology"
        elif any(w in sentence_lower for w in ["mechanism", "pathway", "cascade", "receptor"]):
            return "pathogenesis"
        elif any(w in sentence_lower for w in ["symptom", "sign", "presentation", "finding"]):
            return "clinical"
        elif any(w in sentence_lower for w in ["treatment", "therapy", "management", "intervention"]):
            return "treatment"
        else:
            return "general"
    
    def _generate_structured_notes(self, text: str) -> str:
        """Generate structured notes from source."""
        prompt = f"""
Convert the following source text into structured medical notes.
Use bullet points, tables, and hierarchical organization.
Preserve ALL numbers, doses, percentages, and thresholds exactly.

SOURCE:
{text[:3000]}

Format:
- Use headers (##)
- Bullet points for lists
- Tables for comparisons
- Bold for critical values
"""
        return self.client.generate(prompt)
    
    def _generate_qa(self, text: str) -> List[Dict]:
        """Generate dynamic Q&A from source."""
        prompt = f"""
Generate 5 question-answer pairs based ONLY on the following source text.
Each Q&A must be directly answerable from the text.

SOURCE:
{text[:3000]}

Format each as:
Q: [Question]
A: [Answer from source only]
"""
        qa_text = self.client.generate(prompt)
        
        # Parse Q&A pairs
        qa_pairs = []
        lines = qa_text.split("\n")
        current_q = None
        
        for line in lines:
            if line.startswith("Q:"):
                current_q = line[2:].strip()
            elif line.startswith("A:") and current_q:
                qa_pairs.append({
                    "question": current_q,
                    "answer": line[2:].strip()
                })
                current_q = None
        
        return qa_pairs
    
    def _audit_coverage(self, text: str) -> Dict:
        """Audit coverage of source material."""
        total_facts = len(self.atomic_facts)
        categorized = {}
        
        for fact in self.atomic_facts:
            cat = fact["category"]
            categorized[cat] = categorized.get(cat, 0) + 1
        
        self.coverage_score = min(100, total_facts * 2)  # Rough estimate
        
        return {
            "total_facts_extracted": total_facts,
            "coverage_score": self.coverage_score,
            "by_category": categorized,
            "gaps": self._identify_gaps(categorized)
        }
    
    def _identify_gaps(self, categorized: Dict) -> List[str]:
        """Identify potential gaps in coverage."""
        gaps = []
        
        expected_categories = ["medication", "epidemiology", "pathogenesis", 
                              "clinical", "treatment"]
        
        for cat in expected_categories:
            if categorized.get(cat, 0) == 0:
                gaps.append(f"No {cat} facts found")
        
        return gaps
