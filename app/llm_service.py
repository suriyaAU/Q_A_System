# llm_service.py
import requests

class LLMService:
    def generate_answer(self, prompt: str) -> str:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )
        print("Joel it's OLLAMA!!!")
        return response.json()["response"]