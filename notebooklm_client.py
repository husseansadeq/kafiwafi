class NotebookLMClient:
    def __init__(self, api_key=None):
        self.api_key = api_key
    def generate_podcast_script(self, topic, sections, language="en"):
        if language == "ar":
            return f"بودكاست: {topic}\n" + "\n".join([f"- {s}" for s in sections])
        return f"Podcast: {topic}\n" + "\n".join([f"- {s}" for s in sections])
