# quality/atomic_ledger.py
# F0001-style fact tracking


class AtomicLedger:
    """
    Tracks atomic facts with unique IDs (F0001, F0002, etc.).
    """
    
    def __init__(self):
        self.facts = []
        self.counter = 0
    
    def add_fact(self, fact_id: str = None, statement: str = "",
                 source: str = "", chapter: str = "",
                 verified: bool = False) -> str:
        """
        Add fact to ledger.
        """
        if fact_id is None:
            self.counter += 1
            fact_id = f"F{self.counter:04d}"
        
        fact = {
            "id": fact_id,
            "statement": statement,
            "source": source,
            "chapter": chapter,
            "verified": verified,
            "timestamp": self._get_timestamp()
        }
        
        self.facts.append(fact)
        return fact_id
    
    def query(self, topic: str = None, source: str = None,
              verified_only: bool = False) -> List[Dict]:
        """
        Query facts by criteria.
        """
        results = self.facts
        
        if topic:
            results = [f for f in results if topic.lower() in f["chapter"].lower()]
        
        if source:
            results = [f for f in results if source.lower() in f["source"].lower()]
        
        if verified_only:
            results = [f for f in results if f["verified"]]
        
        return results
    
    def verify_fact(self, fact_id: str) -> bool:
        """Mark fact as verified."""
        for fact in self.facts:
            if fact["id"] == fact_id:
                fact["verified"] = True
                return True
        return False
    
    def get_statistics(self) -> Dict:
        """Get ledger statistics."""
        total = len(self.facts)
        verified = sum(1 for f in self.facts if f["verified"])
        
        by_chapter = {}
        for fact in self.facts:
            ch = fact["chapter"]
            by_chapter[ch] = by_chapter.get(ch, 0) + 1
        
        return {
            "total_facts": total,
            "verified_facts": verified,
            "verification_rate": verified / max(total, 1),
            "by_chapter": by_chapter
        }
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()
