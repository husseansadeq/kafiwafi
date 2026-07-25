# sections/opening_act.py
# Opening Act — Clinical vignette


class OpeningActSection:
    """Generates clinical vignette."""
    
    def __init__(self, language: str = "en"):
        self.language = language
    
    def generate(self, topic: str) -> str:
        # In real implementation, this would call AI
        # Here we provide template
        
        templates = {
            "Asthma": """
**Clinical Vignette**

A 25-year-old female presents to the emergency department with sudden onset of wheezing and shortness of breath. She reports similar episodes in the past, often triggered by dust and cold weather. Tonight, she was at a friend's house with a cat when symptoms began.

**Vital Signs:**
- BP: 130/80 mmHg
- HR: 110 bpm
- RR: 28/min
- SpO2: 92% on room air
- Temp: 37.0°C

**Physical Exam:**
- Audible wheezing
- Prolonged expiration
- Accessory muscle use
- Unable to speak in full sentences

**Questions:**
1. What is your immediate management?
2. What classification of asthma severity is this?
3. What are the step-up options after acute management?
""",
            "default": f"""
**Clinical Vignette: {topic}**

A patient presents with symptoms suggestive of {topic}.

**Key Features:**
- Age and demographics
- Chief complaint
- Relevant history
- Physical findings

**Clinical Questions:**
1. What is the most likely diagnosis?
2. What investigations would you order?
3. What is the initial management?
"""
        }
        
        return templates.get(topic, templates["default"])
