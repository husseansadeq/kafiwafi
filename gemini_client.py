import requests, time
class GeminiClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models"
    def generate(self, prompt: str, temperature=0.3, max_tokens=2000, max_retries=2):
        model = "gemini-1.5-flash"
        url = f"{self.base_url}/{model}:generateContent?key={self.api_key}"
        data = {"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens}}
        attempt = 0
        while True:
            try:
                r = requests.post(url, headers={"Content-Type": "application/json"}, json=data, timeout=120)
                r.raise_for_status()
                return r.json()["candidates"][0]["content"]["parts"][0]["text"]
            except requests.exceptions.HTTPError as e:
                if r.status_code == 400:
                    return "Error 400: Invalid Gemini API key or model unavailable."
                if r.status_code == 429:
                    if attempt < max_retries:
                        retry_after = float(r.headers.get("retry-after", 2 ** (attempt + 1)))
                        time.sleep(retry_after)
                        attempt += 1
                        continue
                    return "Error 429: Rate limit hit on Gemini. Wait a bit before generating again — the free tier has a low requests-per-minute cap."
                return f"HTTP Error {r.status_code}: {e}"
            except Exception as e:
                return f"Error: {e}"
