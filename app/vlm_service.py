# app/vlm_service.py
import base64
import requests

class VLMService:
    def __init__(self, model="llava:13b"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def explain_image(self, image_path: str) -> str:
        print("here i am suriya")
        with open(image_path, "rb") as f:
            img_b64 = base64.b64encode(f.read()).decode()

        prompt = """
You are analyzing a diagram or image from a document.
Explain the process step by step.
Mention decision points and flow if present.
Do not hallucinate missing details.
"""

        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "images": [img_b64],
                "stream": False
            }
        )

        return response.json()["response"]
