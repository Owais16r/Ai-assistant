import requests
import json
from config.settings import settings
import google.generativeai as genai

class LLMService:
    @staticmethod
    def generate_response(prompt: str, system_prompt: str = None, stream: bool = False):
        # 1. First attempt local Ollama (Llama 3)
        url = f"{settings.OLLAMA_BASE_URL}/api/generate"
        payload = {
            "model": settings.DEFAULT_LLM_MODEL,
            "prompt": prompt,
            "system": system_prompt or "You are HYBRID_AI, an advanced universal assistant with comprehensive knowledge in General Knowledge, Human Anatomy, Programming Languages (Python, Java, C++, JS, etc.), Math, Science, and Languages. Provide detailed, expert answers.",
            "stream": False
        }
        try:
            response = requests.post(url, json=payload, timeout=45)
            if response.status_code == 200:
                data = response.json()
                res_text = data.get("response", "").strip()
                if res_text:
                    return res_text
        except Exception:
            pass # Fallback to Gemini if Ollama offline

        # 2. Fallback to Gemini API if key is provided and local model fails
        if settings.GEMINI_API_KEY:
            try:
                genai.configure(api_key=settings.GEMINI_API_KEY)
                model = genai.GenerativeModel('gemini-3.5-flash')
                gemini_res = model.generate_content(prompt)
                if gemini_res and gemini_res.text:
                    return gemini_res.text
            except Exception as e:
                return f"Error using Gemini Fallback API: {str(e)}"

        return "Error: Local Ollama model is offline. Please run 'ollama serve' or provide a GEMINI_API_KEY in your .env file."
