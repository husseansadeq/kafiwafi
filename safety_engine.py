class SafetyEngine:
    def analyze(self, text="", drugs=None, patient_context=None):
        emergencies = []
        text_lower = text.lower()
        emergency_keywords = {
            "cardiac arrest": "Immediate ACLS required",
            "shock": "Assess and treat immediately",
            "sepsis": "Sepsis bundle within 1 hour",
            "anaphylaxis": "Epinephrine immediately",
            "stroke": "Time-critical: thrombolysis window",
            "mi": "STEMI protocol",
            "respiratory failure": "Intubation readiness",
            "dka": "Insulin + fluids + potassium monitoring",
            "hyperkalemia": "Calcium + insulin/glucose"
        }
        for kw, action in emergency_keywords.items():
            if kw in text_lower:
                emergencies.append({"keyword": kw, "action": action})
        return {"emergencies": emergencies, "drug_safety": [], "overall_safety_score": 1.0, "block_completion": False, "critical_violation": len(emergencies) > 0}
