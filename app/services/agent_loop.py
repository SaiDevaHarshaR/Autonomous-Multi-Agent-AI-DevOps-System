from app.core.llm import call_llm
from app.agents import logs_agent, metrics_agent, memory_agent
from app.core.logger import log_event
import json

MAX_STEPS = 5

def agent_loop(issue, logs, metrics):
    context = f"Issue: {issue}"
    history = []

    for step in range(MAX_STEPS):

        log_event(f"Step {step} started")

        prompt = f"""
        You are a DevOps AI Planner.

        Context:
        {context}

        History:
        {history}

        Decide next action:
        - analyze_logs
        - analyze_metrics
        - query_memory
        - finish

        Output JSON:
        {{
            "action": "...",
            "reason": "..."
        }}
        """

        decision = call_llm(prompt)
        decision = json.loads(decision)

        action = decision["action"]

        log_event(f"Step {step} decision: {action}")

        if action == "finish":
            log_event("Agent loop finished")
            break

        if action == "analyze_logs":
            result = logs_agent.analyze_logs(logs)

        elif action == "analyze_metrics":
            result = metrics_agent.analyze_metrics(metrics)

        elif action == "query_memory":
            result = memory_agent.query_memory(issue)

        else:
            result = "Unknown action"

        log_event(f"Step {step} result: {result}")

        history.append({action: result})
        context += f"\n{action}: {result}"

    return history