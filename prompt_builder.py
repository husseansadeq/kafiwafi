class PromptBuilder:
    def build(self, config, sections):
        mode_desc = {
            "complete_topic": "a comprehensive multi-section medical review",
            "quick_review": "a rapid clinical summary for urgent review",
            "board_review": "a high-yield board examination review with memory anchors",
            "emergency_icu": "an emergency/ICU stabilization and management protocol",
            "drug_monograph": "a detailed drug monograph",
            "procedure_guide": "a step-by-step clinical procedure guide",
            "comparison": "a head-to-head comparative analysis",
            "evidence_guideline": "an evidence-based guideline summary",
            "patient_education": "a patient-friendly educational summary",
            "student_resident": "a teaching-focused clinical overview",
            "consultant_level": "a consultant-level deep-dive analysis",
            "source_locked_coverage": "a source-locked evidence synthesis",
            "author_textbook": "a textbook-style authoritative chapter",
        }
        mode_label = mode_desc.get(config.mode.value, "medical content")
        topic = config.topic or "Unknown Topic"
        audience = config.audience.value.upper()
        lang = config.language.upper()
        lines = [
            "You are NMAS (Neuro-Medical Authoring System) — an elite medical content engine trusted by clinicians worldwide.",
            "",
            "TASK: Generate " + mode_label + ' for the topic: "' + topic + '"',
            "TARGET AUDIENCE: " + audience,
            "LANGUAGE: " + lang,
            "",
            "REQUIRED SECTIONS (generate each as a clear heading):",
        ]
        for i, section in enumerate(sections, 1):
            lines.append(str(i) + ". " + section.replace("_", " ").title())
        if config.source_text:
            lines.append("")
            lines.append("SOURCE MATERIAL TO INCORPORATE:")
            lines.append(config.source_text)
        lines.append("")
        lines.append("INSTRUCTIONS:")
        lines.append("- Be strictly evidence-based; cite landmark trials and guidelines where relevant.")
        lines.append("- Use precise medical terminology appropriate for the target audience.")
        lines.append("- Include emergency red flags and time-critical actions if applicable.")
        lines.append("- For treatment: first-line, alternatives, contraindications, and monitoring.")
        lines.append("- Format with clear Markdown headings for each section.")
        lines.append("- Keep tone professional, structured, and clinically actionable.")
        lines.append("")
        if config.language == "ar":
            lines.append("Respond entirely in Arabic. Use proper medical Arabic terminology (Fusha).")
        elif config.language == "both":
            lines.append("Respond bilingually: provide Arabic first, then English in parentheses for each section.")
        else:
            lines.append("Respond in English.")
        return "\n".join(lines)
