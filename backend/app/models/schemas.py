from enum import Enum
from pydantic import BaseModel, Field


class Signal(str, Enum):
    LONG = "LONG"
    SHORT = "SHORT"
    NEUTRAL = "NEUTRAL"
    HOLD = "HOLD"


class SentimentOutput(BaseModel):
    sentiment_score: float = Field(..., ge=-1.0, le=1.0, description="시장 감성 점수 (-1: 극단 약세, +1: 극단 강세)")
    confidence: float = Field(..., ge=0.0, le=1.0)
    summary: str


class TechnicalOutput(BaseModel):
    technical_signal: Signal
    strength: float = Field(..., ge=0.0, le=1.0, description="신호 강도")
    indicators: dict


class TraderOutput(BaseModel):
    action: Signal
    position_size: float = Field(..., ge=0.0, le=1.0, description="진입 비중 (0.0 ~ 1.0)")
    reasoning: str


class RiskOutput(BaseModel):
    approved: bool
    override_reason: str = ""
