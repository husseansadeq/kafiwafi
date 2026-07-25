# modes/complete_topic.py
# Complete Topic — 21-section chapter generator

import time
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field


@dataclass
class SectionResult:
    """Result of generating a single section"""
    name: str
    content: str
    status: str  # "complete", "partial", "failed"
    word_count: int
    generation_time_ms: float
    validation_score: float


@dataclass
class ChapterProgress:
    """Track chapter generation progress"""
    topic: str
    completed: List[str] = field(default_factory=list)
    current: Optional[str] = None
    remaining: int = 21
    total_sections: int = 21
    start_time: float = field(default_factory=time.time)
    
    @property
    def percent_complete(self) -> float:
        return (len(self.completed) / self.total_sections) * 100
    
    @property
    def elapsed_time(self) -> float:
        return time.time() - self.start_time


class CompleteTopicGenerator:
    """
    Generates complete 21-section disease chapters.
    Orchestrates section generation with progress tracking.
    """
    
    SECTION_ORDER = [
        "opening_protocol",
        "opening_act",
        "identity_history",
        "epidemiology",
        "normal_before_disease",
        "classification",
        "pathogenesis",
        "clinical_manifestations",
        "emergency",
        "investigations",
        "differential",
        "risk_stratification",
        "treatment",
        "medication",
        "procedures",
        "special_populations",
        "complications",
        "evidence",
        "future",
        "board_learning",
        "communication",
        "final_audit"
    ]
    
    def __init__(self, client, safety_engine, language: str = "en"):
        self.client = client
        self.safety_engine = safety_engine
        self.language = language
        self.progress = ChapterProgress(topic="")
        self.results: Dict[str, SectionResult] = {}
        self.safety_report = None
    
    def generate(self, topic: str, source_text: Optional[str] = None, 
                 audience: str = "board") -> Dict[str, Any]:
        """
        Generate complete 21-section chapter.
        
        Args:
            topic: Disease/topic name
            source_text: Optional source material
            audience: Target audience level
            
        Returns:
            Dictionary with all sections and metadata
        """
        self.progress = ChapterProgress(topic=topic)
        self.results = {}
        
        # Pre-generation safety check
        if source_text:
            self.safety_report = self.safety_engine.analyze(
                text=source_text,
                drugs=[],
                patient_context={}
            )
        
        chapter = {
            "topic": topic,
            "audience": audience,
            "language": self.language,
            "sections": {},
            "metadata": {
                "total_sections": 21,
                "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                "safety_cleared": self.safety_report is None or 
                                  not self.safety_report.get("block_completion", False)
            }
        }
        
        # Generate each section
        for section_name in self.SECTION_ORDER:
            self.progress.current = section_name
            self.progress.remaining -= 1
            
            result = self.generate_section(
                section_name=section_name,
                topic=topic,
                source_text=source_text,
                audience=audience
            )
            
            self.results[section_name] = result
            chapter["sections"][section_name] = result.content
            
            if result.status == "complete":
                self.progress.completed.append(section_name)
        
        chapter["metadata"]["progress"] = {
            "completed": len(self.progress.completed),
            "percent": self.progress.percent_complete,
            "elapsed_seconds": self.progress.elapsed_time
        }
        
        return chapter
    
    def generate_section(self, section_name: str, topic: str,
                        source_text: Optional[str] = None,
                        audience: str = "board") -> SectionResult:
        """
        Generate a single section using AI client.
        """
        start_time = time.time()
        
        # Build section-specific prompt
        prompt = self._build_section_prompt(
            section_name=section_name,
            topic=topic,
            source_text=source_text,
            audience=audience
        )
        
        try:
            # Call AI client
            content = self.client.generate(prompt)
            
            # Validate content
            validation_score = self._validate_section(content, section_name)
            
            generation_time = (time.time() - start_time) * 1000
            
            return SectionResult(
                name=section_name,
                content=content,
                status="complete" if validation_score > 0.7 else "partial",
                word_count=len(content.split()),
                generation_time_ms=generation_time,
                validation_score=validation_score
            )
            
        except Exception as e:
            return SectionResult(
                name=section_name,
                content=f"Error generating section: {str(e)}",
                status="failed",
                word_count=0,
                generation_time_ms=(time.time() - start_time) * 1000,
                validation_score=0.0
            )
    
    def _build_section_prompt(self, section_name: str, topic: str,
                             source_text: Optional[str] = None,
                             audience: str = "board") -> str:
        """Build specialized prompt for each section type."""
        
        section_prompts = {
            "opening_protocol": f"""
Generate the Opening Protocol section for: {topic}

Include:
- Bismillah ar-Rahman ar-Rahim
- Dedication to patients and learners
- Chapter overview (2-3 sentences)
- Learning objectives (3-5 bullet points)

Language: {self.language}
""",
            
            "opening_act": f"""
Generate the Opening Act (Clinical Vignette) for: {topic}

Create a realistic clinical scenario:
- Patient demographics (age, sex, relevant history)
- Presenting complaint
- Key clinical findings
- Initial vital signs
- What would you do next?

Make it engaging and thought-provoking.
Language: {self.language}
""",
            
            "identity_history": f"""
Generate the Identity & History section for: {topic}

Include:
- Etymology of the disease name
- Historical milestones in understanding
- Key eponyms and their stories
- Evolution of classification systems

Language: {self.language}
""",
            
            "epidemiology": f"""
Generate the Epidemiology section for: {topic}

Include:
- Global prevalence and incidence
- Regional variations (especially Middle East/GCC)
- Age and sex distribution
- Risk factors and protective factors
- Trends over time
- Key statistics with sources

Language: {self.language}
""",
            
            "normal_before_disease": f"""
Generate the Normal Before Disease section for: {topic}

Explain normal physiology first:
- Normal anatomy and function
- Normal values and ranges
- How normal becomes abnormal
- Pathophysiological transition

Build from normal → abnormal for educational clarity.
Language: {self.language}
""",
            
            "classification": f"""
Generate the Classification section for: {topic}

Include:
- Current classification systems
- Phenotypes and endotypes
- Severity grading
- Clinical vs. pathological classification
- Discriminating features between subtypes

Use tables for clarity.
Language: {self.language}
""",
            
            "pathogenesis": f"""
Generate the Pathogenesis section for: {topic}

Include:
- Cellular and molecular mechanisms
- Inflammatory cascades (cytokines: IL-4, IL-5, IL-13, etc.)
- Genetic factors
- Environmental triggers
- Pathway diagrams (describe in text)
- What → Why → How progression

Emphasize mechanistic understanding.
Language: {self.language}
""",
            
            "clinical_manifestations": f"""
Generate the Clinical Manifestations section for: {topic}

Include:
- Cardinal symptoms
- Associated symptoms
- Physical examination findings
- Red flags
- Disease-specific signs
- Variations by phenotype/severity

Organize by system when relevant.
Language: {self.language}
""",
            
            "emergency": f"""
Generate the Emergency Layer section for: {topic}

Include:
- Life-threatening complications
- Emergency recognition criteria
- ABCDE approach if applicable
- Immediate management
- When to call for help
- ICU admission criteria
- Monitoring parameters

⚠️ FLAG all time-critical actions.
Language: {self.language}
""",
            
            "investigations": f"""
Generate the Investigations section for: {topic}

Include:
- First-line tests (bedside, lab, imaging)
- Confirmatory tests
- Monitoring tests
- Interpretation of key findings
- Diagnostic algorithms
- When to order what

Include normal vs. abnormal values.
Language: {self.language}
""",
            
            "differential": f"""
Generate the Differential Diagnosis section for: {topic}

Include:
- Common mimics
- Key discriminators (table format)
- Clinical pearls for differentiation
- When to consider rare diagnoses
- Diagnostic flowchart (text description)

Prioritize by prevalence.
Language: {self.language}
""",
            
            "risk_stratification": f"""
Generate the Risk Stratification section for: {topic}

Include:
- Prognostic scores and calculators
- Risk categories (low/moderate/high)
- Factors worsening prognosis
- Protective factors
- When to escalate care

Include scoring systems with cutoffs.
Language: {self.language}
""",
            
            "treatment": f"""
Generate the Treatment Strategy section for: {topic}

Include:
- Stepwise approach (Step 1 → Step 5)
- Non-pharmacological measures
- Pharmacological hierarchy
- Escalation and de-escalation criteria
- Treatment targets and goals
- Response assessment

Use step tables for clarity.
Language: {self.language}
""",
            
            "medication": f"""
Generate the Medication Intelligence section for: {topic}

Include:
- Drug classes and mechanisms
- First-line, second-line, third-line
- Dosing (adult + pediatric)
- Renal/hepatic adjustments
- Contraindications
- Monitoring requirements
- Common adverse effects

Create drug summary tables.
Language: {self.language}
""",
            
            "procedures": f"""
Generate the Procedures section for: {topic}

Include:
- Diagnostic procedures
- Therapeutic procedures
- Indications and contraindications
- Step-by-step approach
- Complications and management
- Post-procedure care

When relevant, include decision algorithms.
Language: {self.language}
""",
            
            "special_populations": f"""
Generate the Special Populations section for: {topic}

Include:
- Pregnancy and lactation
- Pediatrics
- Elderly (>65)
- Renal impairment
- Hepatic impairment
- Immunocompromised
- Pregnancy category table

Highlight dose adjustments.
Language: {self.language}
""",
            
            "complications": f"""
Generate the Complications section for: {topic}

Include:
- Acute complications
- Chronic complications
- Organ-specific complications
- Prevention strategies
- Early recognition signs
- Management of complications

Distinguish preventable vs. non-preventable.
Language: {self.language}
""",
            
            "evidence": f"""
Generate the Evidence & Guidelines section for: {topic}

Include:
- Major guidelines (GINA, GOLD, ACC/AHA, etc.)
- Key clinical trials
- Landmark studies
- Meta-analyses
- Areas of controversy
- Evidence gaps

Cite specific trials with year and NNT when possible.
Language: {self.language}
""",
            
            "future": f"""
Generate the Future Medicine section for: {topic}

Include:
- Emerging therapies
- Biologics and precision medicine
- Clinical trials in progress
- Potential paradigm shifts
- Technology integration
- Unmet needs

Be optimistic but realistic.
Language: {self.language}
""",
            
            "board_learning": f"""
Generate the Board Learning section for: {topic}

Include:
- High-yield facts (bullet points)
- Exam traps and common mistakes
- Memory anchors and mnemonics
- One-liners for rapid recall
- Board-style question (1 example)
- Discriminators between similar conditions

Make it memorizable and exam-focused.
Language: {self.language}
""",
            
            "communication": f"""
Generate the Communication section for: {topic}

Include:
- Patient counseling points
- Shared decision-making
- Explaining diagnosis
- Discussing prognosis
- Addressing concerns
- Cultural considerations
- When to refer

Use patient-friendly language.
Language: {self.language}
""",
            
            "final_audit": f"""
Generate the Final Audit section for: {topic}

Include:
- 10-check validation summary
- Key takeaways (5 bullets)
- Red flags to remember
- When to seek help
- Further reading suggestions
- Self-assessment questions (3 MCQs)

End with encouragement.
Language: {self.language}
"""
        }
        
        base_prompt = section_prompts.get(section_name, f"Generate section '{section_name}' for: {topic}")
        
        if source_text:
            base_prompt += f"\n\nSOURCE MATERIAL:\n{source_text[:5000]}\n\nUse only the above source material. Do not add external knowledge."
        
        base_prompt += f"\n\nAudience: {audience}\nOutput in {self.language}."
        
        return base_prompt
    
    def _validate_section(self, content: str, section_name: str) -> float:
        """Validate generated section content."""
        score = 1.0
        
        # Check minimum length
        if len(content) < 100:
            score -= 0.3
        
        # Check for empty or error content
        if content.startswith("Error"):
            score -= 1.0
        
        # Check for required elements by section
        required_elements = {
            "opening_protocol": ["بسم" if self.language == "ar" else "Bismillah"],
            "emergency": ["ABCDE", "critical", "urgent", "immediate"],
            "treatment": ["step", "dose", "mg", "mcg"],
            "medication": ["contraindication", "monitoring", "adverse"],
            "board_learning": ["high-yield", "memory", "mnemonic", "exam"]
        }
        
        elements = required_elements.get(section_name, [])
        missing = sum(1 for elem in elements if elem.lower() not in content.lower())
        score -= (missing / max(len(elements), 1)) * 0.2
        
        return max(0.0, score)
    
    def get_progress(self) -> Dict[str, Any]:
        """Get current generation progress."""
        return {
            "topic": self.progress.topic,
            "completed_sections": self.progress.completed,
            "current_section": self.progress.current,
            "remaining": self.progress.remaining,
            "percent_complete": round(self.progress.percent_complete, 1),
            "elapsed_seconds": round(self.progress.elapsed_time, 1)
        }
    
    def retry_failed_sections(self) -> List[str]:
        """Retry any failed sections."""
        retried = []
        for name, result in self.results.items():
            if result.status == "failed":
                new_result = self.generate_section(
                    section_name=name,
                    topic=self.progress.topic
                )
                self.results[name] = new_result
                if new_result.status == "complete":
                    retried.append(name)
        return retried
