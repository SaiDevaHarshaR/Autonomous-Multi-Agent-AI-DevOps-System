from fastapi import APIRouter
from app.services.agent_loop import agent_loop
from app.models.schemas import AnalyzeRequest, AnalyzeResponse
from app.services.confidence import calculate_confidence

router = APIRouter()

@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(data: AnalyzeRequest):
    history = agent_loop(data.issue, data.logs, data.metrics)
    confidence = calculate_confidence(history)

    return {
        "steps": history,
        "confidence": confidence
    }