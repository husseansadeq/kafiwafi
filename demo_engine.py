class DemoEngine:
    def generate(self, topic: str, mode: str, audience: str, language: str, sections: list) -> str:
        content = []
        content.append(f"# {topic.replace('_', ' ').title()}")
        content.append(f"**Mode:** {mode.replace('_', ' ').title()} | **Audience:** {audience.title()} | **Language:** {language.upper()}")
        content.append("---")
        for section in sections:
            content.append(f"## {section.replace('_', ' ').title()}")
            content.append(self._section_content(section, topic, audience))
            content.append("")
        return "\n\n".join(content)

    def _section_content(self, section: str, topic: str, audience: str) -> str:
        templates = {
            "opening_protocol": f"This section establishes the clinical framework for **{topic}**. Key priorities include rapid assessment, stabilization, and targeted intervention based on current evidence.",
            "opening_act": f"The initial approach to **{topic}** begins with a focused history and physical examination. Identify red flags early and establish a preliminary differential diagnosis.",
            "identity_history": f"**{topic}** has been recognized since antiquity, with modern understanding evolving through landmark trials and molecular research.",
            "epidemiology": f"**{topic}** affects approximately 5-10% of the global population, with higher prevalence in specific demographic groups.",
            "normal_before_disease": f"Understanding normal physiology is essential before discussing **{topic}**. Review homeostatic mechanisms, regulatory pathways, and compensatory systems.",
            "classification": f"**{topic}** is classified by etiology, severity, and anatomical involvement. Major categories include acute vs. chronic, primary vs. secondary, and inherited vs. acquired forms.",
            "pathogenesis": f"The pathogenesis of **{topic}** involves genetic predisposition, environmental triggers, and dysregulated immune or metabolic pathways.",
            "clinical_manifestations": f"Patients with **{topic}** typically present with a constellation of symptoms including pain, functional impairment, and systemic signs.",
            "emergency": f"**RED FLAGS:** Acute decompensation requires immediate intervention. Monitor for hemodynamic instability, altered mental status, and organ failure. Activate emergency protocols without delay.",
            "investigations": f"Diagnostic workup for **{topic}** includes laboratory studies (CBC, CMP, inflammatory markers), imaging (CT/MRI/Ultrasound), and specialized tests.",
            "differential": f"Differential diagnosis includes conditions with overlapping presentations: mimics, complications, and comorbidities. Rule out life-threatening alternatives first.",
            "risk_stratification": f"Risk stratification tools (scores, biomarkers, imaging findings) guide management intensity. High-risk patients require aggressive monitoring and early escalation.",
            "treatment": f"**First-line:** Evidence-based standard therapy. **Second-line:** Alternative for intolerance or failure. **Supportive:** Symptom control and complication prevention.",
            "medication": f"Pharmacotherapy includes disease-modifying agents, symptomatic relief, and prophylactic measures. Monitor for adverse effects, drug interactions, and therapeutic levels.",
            "procedures": f"Interventional options range from minimally invasive techniques to major surgery. Indications, contraindications, and expected outcomes must be discussed with the patient and documented.",
            "special_populations": f"Pediatric, geriatric, pregnant, and immunocompromised patients require modified approaches. Consider pharmacokinetic changes, physiological reserve, and ethical considerations.",
            "complications": f"Common complications include organ dysfunction, infection, thrombosis, and treatment-related adverse events. Early detection and proactive management improve outcomes.",
            "evidence": f"Landmark trials (RCTs, meta-analyses, and registry data) support current recommendations. Key studies demonstrated mortality benefit, symptom reduction, or quality-of-life improvement.",
            "future": f"Emerging therapies include biologics, gene therapy, and precision medicine approaches. Ongoing trials aim to refine targets and reduce off-target effects.",
            "board_learning": f"**High-yield points:** (1) Know the classic presentation, (2) Memorize first-line treatment, (3) Recognize emergency signs, (4) Understand diagnostic criteria, (5) Be familiar with landmark trial names.",
            "communication": f"Explain **{topic}** in plain language. Use teach-back method. Provide written materials. Address cultural beliefs and health literacy. Ensure shared decision-making.",
            "final_audit": f"**Checklist:** Diagnosis confirmed? Treatment initiated? Safety screened? Patient educated? Follow-up arranged? Documentation complete?",
            "high_yield": f"**Must-know for boards:** Etiology, pathognomonic findings, first-line therapy, contraindications, and complications of **{topic}**.",
            "exam_traps": f"Common board traps: confusing **{topic}** with mimics, missing atypical presentations, and selecting contraindicated therapies in specific scenarios.",
            "mcqs": f"**Q1:** What is the first-line treatment for acute **{topic}**?\n**Q2:** Which biomarker is most specific?\n**Q3:** What is the most common complication?",
            "one_liners": f"**{topic}** = [One-sentence definition for rapid recall].",
            "memory_anchors": f"**Mnemonic:** Use association techniques to remember key facts about **{topic}**. Create visual or story-based anchors.",
            "stabilization": f"ABCDE approach. Airway protection, breathing support, circulation restoration. Secure IV access. Continuous monitoring. Prepare for escalation.",
            "first_treatment": f"Immediate interventions: oxygen, fluids, reversal agents, antidotes, or specific antidotes as indicated by **{topic}** protocol.",
            "escalation": f"Criteria for ICU transfer, specialist consultation, or advanced therapies. Do not delay when thresholds are met.",
            "monitoring": f"Vital signs, urine output, lactate, organ-specific markers. Frequency depends on severity. Trend analysis is more valuable than single values.",
            "disposition": f"Admission vs. discharge criteria. Home care instructions. Return precautions. Follow-up timeline.",
            "identity": f"**Generic name**, **Class**, **Mechanism**. Approved indications and off-label uses.",
            "mechanism": f"Molecular target, receptor interaction, and downstream signaling pathway of the therapeutic agent.",
            "pharmacokinetics": f"Absorption, distribution, metabolism, excretion. Half-life, bioavailability, protein binding. Dose adjustments for organ dysfunction.",
            "indications": f"FDA-approved and evidence-based indications. First-line vs. adjunctive role.",
            "contraindications": f"Absolute and relative contraindications. Drug-disease interactions to avoid.",
            "warnings": f"Black box warnings, precautionary statements, and monitoring requirements.",
            "dosage": f"Adult dosing, pediatric dosing, renal/hepatic adjustments, and route of administration.",
            "interactions": f"Major drug-drug interactions, food interactions, and supplement interactions. CYP450 involvement.",
            "preparation": f"Patient positioning, skin preparation, informed consent, and pre-procedure checklist.",
            "equipment": f"Required instruments, monitoring devices, and emergency backup equipment.",
            "steps": f"Step-by-step procedural description with critical safety checkpoints.",
            "post_procedure": f"Recovery monitoring, complication surveillance, and discharge criteria.",
            "what_is_it": f"**{topic}** is a medical condition that affects [system]. It means [simple explanation] for patients and families.",
            "causes": f"Common causes include genetics, lifestyle factors, infections, and environmental exposures. Not your fault — focus on management.",
            "symptoms": f"Watch for: pain, fatigue, changes in function, or warning signs. Keep a symptom diary.",
            "when_to_seek_help": f"Call emergency services if: chest pain, difficulty breathing, severe bleeding, confusion, or sudden weakness. Call your doctor if symptoms worsen.",
            "treatment_overview": f"Treatment may include medications, lifestyle changes, procedures, or rehabilitation. Your care team will personalize the plan.",
            "lifestyle": f"Diet, exercise, sleep, stress management, and smoking cessation all play a role in managing **{topic}**.",
            "follow_up": f"Keep all appointments. Bring medication list. Ask questions. Know your targets.",
            "resources": f"Reliable sources: medical society guidelines, patient advocacy groups, and hospital education materials.",
            "overview": f"**{topic}** overview for learners: definition, prevalence, and clinical importance.",
            "pathophysiology": f"Mechanism of disease from cellular level to organ dysfunction. Understand the cascade.",
            "clinical_features": f"Classic and atypical presentations. Pearls from bedside examination.",
            "diagnosis": f"Diagnostic criteria, essential tests, and interpretation pitfalls.",
            "management": f"Stepwise management algorithm from diagnosis to follow-up.",
            "teaching_points": f"Key teaching points for rounds and case discussions.",
        }
        return templates.get(section, f"Detailed discussion of {section.replace('_', ' ')} in the context of {topic}.")
