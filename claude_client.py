import requests, time
class ClaudeClient:
    API_URL = "https://api.anthropic.com/v1/messages"
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.headers = {"x-api-key": api_key, "Content-Type": "application/json", "anthropic-version": "2023-06-01"}
    def generate(self, prompt: str, temperature=0.3, max_tokens=2000, model="claude-3-sonnet-20240229", max_retries=2):
        data = {"model": model, "max_tokens": max_tokens, "temperature": temperature, "system": "You are NMAS, an elite medical authoring assistant.", "messages": [{"role": "user", "content": prompt}]}
        attempt = 0
        while True:
            try:
                r = requests.post(self.API_URL, headers=self.headers, json=data, timeout=120)
                r.raise_for_status()
                return r.json()["content"][0]["text"]
            except requests.exceptions.HTTPError as e:
                if r.status_code == 401:
                    return "Error 401: Invalid Anthropic API key. Check the key in secrets.toml or the sidebar."
                if r.status_code == 429:
                    if attempt < max_retries:
                        retry_after = float(r.headers.get("retry-after", 2 ** (attempt + 1)))
                        time.sleep(retry_after)
                        attempt += 1
                        continue
                    return "Error 429: Rate limit hit on Claude. Wait a bit before generating again, or check your Anthropic plan's requests-per-minute limit."
                return f"HTTP Error {r.status_code}: {e}"
            except Exception as e:
                return f"Error: {e}"
