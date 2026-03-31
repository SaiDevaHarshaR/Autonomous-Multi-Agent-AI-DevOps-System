
import json
from app.core.llm import call_llm

def plan_task(issue: str):
    prompt = f"""..."""

    response = call_llm(prompt)

    return json.loads(response)  # 🔥 critical fix