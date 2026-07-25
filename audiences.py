# config/audiences.py
# Audience level definitions

from enum import Enum


class Audience(Enum):
    """Target audience levels"""
    STUDENT = "student"
    RESIDENT = "resident"
    BOARD = "board"
    CONSULTANT = "consultant"


AUDience_DISPLAY_NAMES = {
    Audience.STUDENT: "🎓 Medical Student",
    Audience.RESIDENT: "👨‍⚕️ Resident",
    Audience.BOARD: "📝 Board Candidate",
    Audience.CONSULTANT: "⭐ Consultant"
}


AUDIENCE_DESCRIPTIONS = {
    Audience.STUDENT: "Emphasize mechanisms, basic principles, foundational concepts. Use analogies. Build from physiology to pathology.",
    Audience.RESIDENT: "Emphasize clinical reasoning, differential diagnosis, management algorithms, practical application. Include common pitfalls.",
    Audience.BOARD: "Emphasize high-yield facts, exam traps, discriminators, one-liners, board-style questions. Focus on evidence-based management.",
    Audience.CONSULTANT: "Emphasize controversies, competing guidelines, edge cases, multi-morbidity, evidence limitations, expert reasoning."
}
