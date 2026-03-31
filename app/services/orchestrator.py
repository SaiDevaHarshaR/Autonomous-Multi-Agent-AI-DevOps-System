import asyncio
from app.agents import planner, logs_agent, metrics_agent, memory_agent
from app.core.cache import get_cache, set_cache

async def run_agents(issue, logs, metrics):
    cache_key = f"{issue}"

    cached = get_cache(cache_key)
    if cached:
        return cached

    plan = planner.plan_task(issue)

    tasks = {}

    if plan.get("logs"):
        tasks["logs"] = asyncio.to_thread(logs_agent.analyze_logs, logs)

    if plan.get("metrics"):
        tasks["metrics"] = asyncio.to_thread(metrics_agent.analyze_metrics, metrics)

    if plan.get("memory"):
        tasks["memory"] = asyncio.to_thread(memory_agent.query_memory, issue)

    results_list = await asyncio.gather(*tasks.values())

    results = dict(zip(tasks.keys(), results_list))

    set_cache(cache_key, results)

    return results