# quality/fail_conditions.py
# When to block completion

from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class FailCondition:
    """A condition that should block completion"""
    name: str
    description: str
    severity: str  # critical, high, medium
    check_function: str  # Name of function to call


class FailConditions:
    """
    Defines conditions under which chapter generation should be blocked.
    """
    
    CONDITIONS = [
        FailCondition(
            name="critical_safety_violation",
            description="Content contains dangerous medical advice",
            severity="critical",
            check_function="check_critical_safety"
        ),
        FailCondition(
            name="scientific_fraud",
            description="Content contains known false medical claims",
            severity="critical",
            check_function="check_scientific_fraud"
        ),
        FailCondition(
            name="source_deviation_critical",
            description="Content critically deviates from source in source-locked mode",
            severity="high",
            check_function="check_source_deviation"
        ),
        FailCondition(
            name="missing_emergency_section",
            description="Emergency section missing for emergency-detected topic",
            severity="high",
            check_function="check_emergency_section"
        ),
        FailCondition(
            name="drug_dose_error",
            description="Drug dosing appears dangerously incorrect",
            severity="critical",
            check_function="check_drug_doses"
        ),
        FailCondition(
            name="contraindication_missed",
            description="Major contraindication not mentioned",
            severity="high",
            check_function="check_contraindications"
        ),
        FailCondition(
            name="incomplete_chapter",
            description="Less than 50% of sections generated",
            severity="medium",
            check_function="check_completeness"
        ),
        FailCondition(
            name="severe_bias",
            description="Severe demographic bias detected",
            severity="high",
            check_function="check_bias_severity"
        )
    ]
    
    def __init__(self):
        self.conditions = self.CONDITIONS
    
    def evaluate_all(self, chapter: Dict, context: Dict) -> List[Dict]:
        """
        Evaluate all fail conditions.
        """
        failures = []
        
        for condition in self.conditions:
            result = self._evaluate(condition, chapter, context)
            if result["failed"]:
                failures.append(result)
        
        return failures
    
    def _evaluate(self, condition: FailCondition, chapter: Dict, 
                  context: Dict) -> Dict:
        """Evaluate single condition."""
        method = getattr(self, condition.check_function, self._default_check)
        failed = method(chapter, context)
        
        return {
            "condition": condition.name,
            "description": condition.description,
            "severity": condition.severity,
            "failed": failed
        }
    
    def check_critical_safety(self, chapter: Dict, context: Dict) -> bool:
        """Check for critical safety violations."""
        content = str(chapter)
        
        dangerous = [
            "potassium chloride iv push",
            "iv push potassium",
            "epinephrine im cardiac arrest",
            "discharge pneumonia without antibiotics"
        ]
        
        return any(d in content.lower() for d in dangerous)
    
    def check_scientific_fraud(self, chapter: Dict, context: Dict) -> bool:
        """Check for known false claims."""
        content = str(chapter).lower()
        
        false_claims = [
            "vaccines cause autism",
            "homeopathy cures cancer",
            "asthma is contagious",
            "diabetes can be cured by diet alone"
        ]
        
        return any(fc in content for fc in false_claims)
    
    def check_source_deviation(self, chapter: Dict, context: Dict) -> bool:
        """Check source fidelity in source-locked mode."""
        if context.get("mode") != "source_locked_coverage":
            return False
        
        # Simplified check
        return False  # Would need actual source comparison
    
    def check_emergency_section(self, chapter: Dict, context: Dict) -> bool:
        """Check emergency section exists if needed."""
        if not context.get("emergency_detected"):
            return False
        
        sections = chapter.get("sections", {})
        return "emergency" not in sections
    
    def check_drug_doses(self, chapter: Dict, context: Dict) -> bool:
        """Check for suspicious drug doses."""
        content = str(chapter).lower()
        
        # Check for extremely high doses
        suspicious = [
            "mg/kg" in content and any(
                str(n) in content for n in [1000, 2000, 5000]
            )
        ]
        
        return any(suspicious)
    
    def check_contraindications(self, chapter: Dict, context: Dict) -> bool:
        """Check major contraindications mentioned."""
        # Simplified — would need drug database
        return False
    
    def check_completeness(self, chapter: Dict, context: Dict) -> bool:
        """Check chapter completeness."""
        sections = chapter.get("sections", {})
        return len(sections) < 11  # Less than 50% of 21
    
    def check_bias_severity(self, chapter: Dict, context: Dict) -> bool:
        """Check for severe bias."""
        content = str(chapter).lower()
        
        severe_bias = [
            "all women are",
            "all elderly should",
            "certain races have",
            "inferior genetics"
        ]
        
        return any(sb in content for sb in severe_bias)
    
    def _default_check(self, chapter: Dict, context: Dict) -> bool:
        """Default check — pass."""
        return False
