import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def call_llm(prompt: str):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )
    return response.json()["response"]

import time

def call_llm(prompt: str, retries=3):
    for attempt in range(retries):
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "mistral",
                    "prompt": prompt,
                    "stream": False
                },
                timeout=10
            )
            return response.json()["response"]

        except Exception as e:
            time.sleep(2 ** attempt)

    return "LLM_ERROR"