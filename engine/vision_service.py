import requests
import base64
from config.settings import settings
import google.generativeai as genai

class VisionService:
    @staticmethod
    def analyze_image(image_path: str, prompt: str = "Describe this image and summarize its contents in detail."):
        # Try local LLaVA first
        url = f"{settings.OLLAMA_BASE_URL}/api/generate"
        try:
            with open(image_path, "rb") as image_file:
                encoded_image = base64.b64encode(image_file.read()).decode('utf-8')
                
            payload = {
                "model": settings.DEFAULT_VISION_MODEL,
                "prompt": prompt,
                "images": [encoded_image],
                "stream": False
            }
            response = requests.post(url, json=payload, timeout=60)
            if response.status_code == 200:
                res = response.json().get("response", "").strip()
                if res:
                    return res
        except Exception:
            pass

        # Fallback to Gemini Vision if key provided
        if settings.GEMINI_API_KEY:
            try:
                genai.configure(api_key=settings.GEMINI_API_KEY)
                model = genai.GenerativeModel('gemini-1.5-flash')
                sample_file = genai.upload_file(image_path)
                response = model.generate_content([sample_file, prompt])
                return response.text
            except Exception as e:
                return f"Gemini Vision Error: {str(e)}"

        return "Could not process image. Ensure Ollama with llava is running or provide GEMINI_API_KEY."
