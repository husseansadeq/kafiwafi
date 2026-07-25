from enum import Enum
from dataclasses import dataclass
from typing import Optional, List

class Mode(Enum):
    SOURCE_LOCKED_COVERAGE = "source_locked_coverage"
    COMPLETE_TOPIC = "complete_topic"
    QUICK_REVIEW = "quick_review"
    BOARD_REVIEW = "board_review"
    CONSULTANT_LEVEL = "consultant_level"
    STUDENT_RESIDENT = "student_resident"
    EMERGENCY_ICU = "emergency_icu"
    DRUG_MONOGRAPH = "drug_monograph"
    PROCEDURE_GUIDE = "procedure_guide"
    COMPARISON = "comparison"
    AUTHOR_TEXTBOOK = "author_textbook"
    PATIENT_EDUCATION = "patient_education"
    EVIDENCE_GUIDELINE = "evidence_guideline"

class Audience(Enum):
    STUDENT = "student"
    RESIDENT = "resident"
    BOARD = "board"
    CONSULTANT = "consultant"

@dataclass
class TaskConfig:
    mode: Mode
    topic: Optional[str] = None
    audience: Audience = Audience.BOARD
    source_text: Optional[str] = None
    source_files: Optional[List[str]] = None
    evidence_enriched: bool = False
    language: str = "en"
    emergency_detected: bool = False
    def __post_init__(self):
        if self.source_text:
            self.emergency_detected = self._detect_emergency(self.source_text)
    def _detect_emergency(self, text: str) -> bool:
        keywords = ["cardiac arrest", "shock", "sepsis", "anaphylaxis", "stroke", "mi", "acute", "emergency", "critical", "respiratory failure", "dka", "hyperkalemia"]
        return any(kw in text.lower() for kw in keywords)

class NMASRouter:
    def route(self, config: TaskConfig) -> dict:
        sections = {
            Mode.COMPLETE_TOPIC: ["opening_protocol", "opening_act", "identity_history", "epidemiology", "normal_before_disease", "classification", "pathogenesis", "clinical_manifestations", "emergency", "investigations", "differential", "risk_stratification", "treatment", "medication", "procedures", "special_populations", "complications", "evidence", "future", "board_learning", "communication", "final_audit"],
            Mode.QUICK_REVIEW: ["opening_protocol", "emergency", "treatment", "final_audit"],
            Mode.BOARD_REVIEW: ["opening_protocol", "high_yield", "exam_traps", "mcqs", "one_liners", "memory_anchors", "final_audit"],
            Mode.EMERGENCY_ICU: ["opening_protocol", "emergency", "stabilization", "first_treatment", "escalation", "monitoring", "disposition"],
            Mode.DRUG_MONOGRAPH: ["identity", "mechanism", "pharmacokinetics", "indications", "contraindications", "warnings", "dosage", "interactions", "monitoring", "special_populations", "evidence"],
            Mode.PROCEDURE_GUIDE: ["indications", "contraindications", "preparation", "equipment", "steps", "complications", "post_procedure", "evidence"],
            Mode.COMPARISON: ["identity_a", "identity_b", "mechanism_comparison", "efficacy", "safety", "indications", "contraindications", "guideline_position", "clinical_scenarios", "evidence"],
            Mode.EVIDENCE_GUIDELINE: ["guideline_identity", "scope", "recommendations", "evidence_table", "gaps", "future_directions"],
            Mode.PATIENT_EDUCATION: ["what_is_it", "causes", "symptoms", "when_to_seek_help", "treatment_overview", "lifestyle", "follow_up", "resources"],
            Mode.STUDENT_RESIDENT: ["overview", "pathophysiology", "clinical_features", "diagnosis", "management", "teaching_points", "memory_anchors"],
        }.get(config.mode, [])
        return {"mode": config.mode, "prompt": "NMAS Prompt", "sections": sections, "validation_rules": [], "estimated_cost": "~$0.50-2.00"}

def route_task(mode: str, topic: Optional[str] = None, source_text: Optional[str] = None, audience: str = "board", language: str = "en") -> dict:
    return NMASRouter().route(TaskConfig(Mode(mode), topic, Audience(audience), source_text, language=language))
