import requests, time
class DeepSeekClient:
    API_URL = "https://api.deepseek.com/chat/completions"
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    def generate(self, prompt: str, temperature=0.3, max_tokens=2000, model="deepseek-chat", max_retries=2):
        data = {"model": model, "messages": [{"role": "system", "content": "You are NMAS, an elite medical authoring assistant."}, {"role": "user", "content": prompt}], "temperature": temperature, "max_tokens": max_tokens}
        attempt = 0
        while True:
            try:
                r = requests.post(self.API_URL, headers=self.headers, json=data, timeout=120)
                r.raise_for_status()
                return r.json()["choices"][0]["message"]["content"]
            except requests.exceptions.HTTPError as e:
                if r.status_code == 401:
                    return "Error 401: Invalid DeepSeek API key. Check the key in secrets.toml or the sidebar."
                if r.status_code == 429:
                    if attempt < max_retries:
                        retry_after = float(r.headers.get("retry-after", 2 ** (attempt + 1)))
                        time.sleep(retry_after)
                        attempt += 1
                        continue
                    return "Error 429: Rate limit hit on DeepSeek. Wait a bit before generating again, or check your DeepSeek account's rate limits."
                return f"HTTP Error {r.status_code}: {e}"
            except Exception as e:
                return f"Error: {e}"
