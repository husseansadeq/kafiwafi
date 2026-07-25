class CumulativeLedger:
    def __init__(self, db_session=None): self.facts = []
    def add_fact(self, fact_id, content, source="", chapter="", verified=False): self.facts.append({"fact_id": fact_id, "content": content})
    def query(self, **kwargs): return self.facts
