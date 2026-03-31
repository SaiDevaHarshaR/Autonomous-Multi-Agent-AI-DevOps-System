from app.services.orchestrator import run_agents
from app.services.rca_generator import generate_rca

async def process_incident(data):
    results = await run_agents(
        data["issue"],
        data["logs"],
        data["metrics"]
    )

    rca = generate_rca(results)

    return {"results": results, "rca": rca}