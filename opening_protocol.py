# sections/opening_protocol.py
# Opening Protocol Section — Bismillah + dedication

from typing import Optional


class OpeningProtocolSection:
    """Generates opening protocol with Bismillah and learning objectives."""
    
    def __init__(self, language: str = "en"):
        self.language = language
    
    def generate(self, topic: str, source_text: Optional[str] = None) -> str:
        if self.language == "ar":
            return self._generate_arabic(topic)
        elif self.language == "both":
            return self._generate_bilingual(topic)
        else:
            return self._generate_english(topic)
    
    def _generate_arabic(self, topic: str) -> str:
        return f"""
بسم الله الرحمن الرحيم

الحمد لله رب العالمين، والصلاة والسلام على أشرف الأنبياء والمرسلين.

📖 **فصل: {topic}**

**أهداف التعلم:**
• فهم آلية المرض والتشخيص
• معرفة خيارات العلاج
• التعرف على الحالات الطارئة
• تطبيق المبادئ السريرية

**نظرة عامة:**
هذا الفصل يغطي {topic} بشكل شامل، من الفسيولوجيا المرضية إلى العلاج.

---
"""
    
    def _generate_english(self, topic: str) -> str:
        return f"""
Bismillah ar-Rahman ar-Rahim

📖 **Chapter: {topic}**

**Learning Objectives:**
• Understand disease mechanism and diagnosis
• Know treatment options
• Recognize emergency presentations
• Apply clinical principles

**Overview:**
This chapter covers {topic} comprehensively, from pathophysiology to treatment.

---
"""
    
    def _generate_bilingual(self, topic: str) -> str:
        return f"""
بسم الله الرحمن الرحيم | Bismillah ar-Rahman ar-Rahim

📖 **فصل | Chapter: {topic}**

**أهداف التعلم | Learning Objectives:**
• فهم آلية المرض | Understand disease mechanism
• معرفة خيارات العلاج | Know treatment options
• التعرف على الحالات الطارئة | Recognize emergencies
• تطبيق المبادئ السريرية | Apply clinical principles

**نظرة عامة | Overview:**
هذا الفصل يغطي {topic} بشكل شامل | This chapter covers {topic} comprehensively.

---
"""
