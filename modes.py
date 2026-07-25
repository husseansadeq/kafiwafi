# config/modes.py
# Mode definitions for NMAS

from enum import Enum


class Mode(Enum):
    """13 operational modes per NMAS Constitution v4.0"""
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


MODE_DISPLAY_NAMES = {
    Mode.COMPLETE_TOPIC: "📚 Complete Topic (21 sections)",
    Mode.QUICK_REVIEW: "⚡ Quick Review",
    Mode.BOARD_REVIEW: "📝 Board Review",
    Mode.CONSULTANT_LEVEL: "👨‍⚕️ Consultant Level",
    Mode.EMERGENCY_ICU: "🚨 Emergency/ICU",
    Mode.DRUG_MONOGRAPH: "💊 Drug Monograph",
    Mode.PROCEDURE_GUIDE: "🔧 Procedure Guide",
    Mode.COMPARISON: "⚖️ Comparison",
    Mode.EVIDENCE_GUIDELINE: "📊 Evidence Guideline",
    Mode.SOURCE_LOCKED_COVERAGE: "🔒 Source-Locked Coverage",
    Mode.AUTHOR_TEXTBOOK: "✍️ Author Textbook",
    Mode.PATIENT_EDUCATION: "👥 Patient Education",
    Mode.STUDENT_RESIDENT: "🎓 Student/Resident"
}


MODE_DESCRIPTIONS = {
    Mode.COMPLETE_TOPIC: "Full 21-section comprehensive chapter",
    Mode.QUICK_REVIEW: "Emergency + treatment summary only",
    Mode.BOARD_REVIEW: "High-yield facts + MCQs + memory anchors",
    Mode.CONSULTANT_LEVEL: "Controversies + edge cases + competing guidelines",
    Mode.EMERGENCY_ICU: "ABCDE + stabilization + first treatment",
    Mode.DRUG_MONOGRAPH: "Complete drug profile with dosing",
    Mode.PROCEDURE_GUIDE: "Step-by-step procedural guide",
    Mode.COMPARISON: "Side-by-side disease comparison",
    Mode.EVIDENCE_GUIDELINE: "Guideline comparison + trial analysis",
    Mode.SOURCE_LOCKED_COVERAGE: "100% source fidelity + atomic facts",
    Mode.AUTHOR_TEXTBOOK: "Textbook chapter authoring",
    Mode.PATIENT_EDUCATION: "Simplified patient-friendly content",
    Mode.STUDENT_RESIDENT: "Learning-focused with mechanisms"
}
