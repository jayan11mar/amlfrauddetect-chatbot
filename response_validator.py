from pydantic import BaseModel, Field
from typing import Optional, Literal

class TransactionAnalysisResponse(BaseModel):
    thought: str = Field(description="Chain-of-thought reasoning")
    risk_score: float = Field(ge=0.0, le=1.0)
    risk_category: Literal["low", "medium", "high"]
    reasoning: str
    recommendation: str

class SARResponse(BaseModel):
    thought: str
    sar_id: str
    suspicious_activity: str
    reporting_entity: str
    description: str

class SanctionsScreenResponse(BaseModel):
    thought: str
    entity_name: str
    match_status: Literal["match", "no_match", "review"]
    confidence: float
    reasoning: str

class GeneralResponse(BaseModel):
    thought: str
    response: str