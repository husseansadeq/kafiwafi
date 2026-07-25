# quality/missing_topics.py
# Audit for gaps


class MissingTopicsAudit:
    """
    Audits chapter for missing topics or gaps.
    """
    
    EXPECTED_TOPICS = {
        "asthma": [
            "inhaled corticosteroids",
            "beta-agonists",
            "stepwise approach",
            "exacerbation",
            "peak flow",
            "spirometry"
        ],
        "diabetes": [
            "hba1c",
            "insulin",
            "metformin",
            "hypoglycemia",
            "complications",
            "screening"
        ],
        "hypertension": [
            "lifestyle modification",
            "thiazide",
            "ace inhibitor",
            "target bp",
            "resistant hypertension"
        ]
    }
    
    def __init__(self):
        self.expected = self.EXPECTED_TOPICS
    
    def audit(self, topic: str, content: str) -> Dict:
        """
        Audit content for missing expected topics.
        """
        topic_lower = topic.lower()
        expected = self.expected.get(topic_lower, [])
        
        content_lower = content.lower()
        
        missing = []
        found = []
        
        for expected_topic in expected:
            if expected_topic in content_lower:
                found.append(expected_topic)
            else:
                missing.append(expected_topic)
        
        coverage = len(found) / max(len(expected), 1)
        
        return {
            "topic": topic,
            "expected_topics": expected,
            "found": found,
            "missing": missing,
            "coverage": coverage,
            "status": "complete" if coverage > 0.8 else "partial" if coverage > 0.5 else "incomplete"
        }
    
    def suggest_additions(self, audit_result: Dict) -> List[str]:
        """Suggest content to add."""
        suggestions = []
        
        for missing in audit_result.get("missing", []):
            suggestions.append(f"Add section on: {missing}")
        
        return suggestions
