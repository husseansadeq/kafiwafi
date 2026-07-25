# modes/drug_monograph.py
# Drug Monograph Mode

from typing import Dict


class DrugMonograph:
    """Complete drug profile."""
    
    def __init__(self, client, safety_engine):
        self.client = client
        self.safety_engine = safety_engine
    
    def generate(self, drug_name: str) -> Dict:
        sections = {}
        
        sections["opening_protocol"] = f"💊 Drug Monograph: {drug_name}"
        sections["identity"] = self._generate_identity(drug_name)
        sections["mechanism"] = self._generate_mechanism(drug_name)
        sections["indications"] = self._generate_indications(drug_name)
        sections["dosing"] = self._generate_dosing(drug_name)
        sections["adjustments"] = self._generate_adjustments(drug_name)
        sections["contraindications"] = self._generate_contraindications(drug_name)
        sections["interactions"] = self._generate_interactions(drug_name)
        sections["monitoring"] = self._generate_monitoring(drug_name)
        sections["adverse_effects"] = self._generate_adverse(drug_name)
        sections["counseling"] = self._generate_counseling(drug_name)
        
        # Safety check
        safety = self.safety_engine.analyze(
            text=str(sections),
            drugs=[drug_name],
            patient_context={}
        )
        
        return {
            "drug": drug_name,
            "mode": "drug_monograph",
            "sections": sections,
            "safety": safety
        }
    
    def _generate_identity(self, drug: str) -> str:
        prompt = f"{drug}: generic name, brand names, drug class, chemical structure description."
        return self.client.generate(prompt, max_tokens=200)
    
    def _generate_mechanism(self, drug: str) -> str:
        prompt = f"{drug}: mechanism of action at molecular level, receptor targets, pathway effects."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_indications(self, drug: str) -> str:
        prompt = f"{drug}: FDA-approved indications, off-label uses, evidence level for each."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_dosing(self, drug: str) -> str:
        prompt = f"{drug}: adult dosing (initial, maintenance, max), pediatric dosing, elderly dosing."
        return self.client.generate(prompt, max_tokens=400)
    
    def _generate_adjustments(self, drug: str) -> str:
        prompt = f"{drug}: renal adjustment (eGFR cutoffs), hepatic adjustment, weight-based dosing."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_contraindications(self, drug: str) -> str:
        prompt = f"{drug}: absolute contraindications, relative contraindications, precautions."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_interactions(self, drug: str) -> str:
        prompt = f"{drug}: major drug interactions (CYP450), food interactions, mechanism of interaction."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_monitoring(self, drug: str) -> str:
        prompt = f"{drug}: therapeutic drug monitoring, lab monitoring, clinical monitoring."
        return self.client.generate(prompt, max_tokens=250)
    
    def _generate_adverse(self, drug: str) -> str:
        prompt = f"{drug}: common adverse effects (>1%), serious adverse effects, black box warnings."
        return self.client.generate(prompt, max_tokens=300)
    
    def _generate_counseling(self, drug: str) -> str:
        prompt = f"{drug}: patient counseling points, what to expect, when to seek help."
        return self.client.generate(prompt, max_tokens=250)
