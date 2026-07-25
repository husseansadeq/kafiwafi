class ArabicUI:
    def __init__(self): self.direction = "rtl"
    def get_direction(self): return "rtl"
    def render_bilingual(self, ar, en): return f"{ar} ({en})"
    def get_arabic_term(self, term): return {"Asthma": "الربو", "heart": "القلب", "Diabetes": "السكري", "Hypertension": "ارتفاع ضغط الدم", "Sepsis": "التسمم الدموي"}.get(term, term)
