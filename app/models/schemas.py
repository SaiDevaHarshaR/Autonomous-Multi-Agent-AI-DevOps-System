from pydantic import BaseModel
from typing import Dict, List, Any

class AnalyzeRequest(BaseModel):
    issue: str
    logs: str
    metrics: Dict[str, Any]

class AnalyzeResponse(BaseModel):
    steps: List[Dict[str, Any]]
    confidence: float