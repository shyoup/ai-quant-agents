import operator
from typing import Annotated, TypedDict


class TradingState(TypedDict):
    # 입력 컨텍스트
    symbol: str
    raw_news: list[str]
    raw_indicators: dict

    # Data Analyst 출력
    sentiment_score: float
    sentiment_confidence: float
    sentiment_summary: str

    # Quant Engineer 출력
    technical_signal: str  # LONG | SHORT | NEUTRAL
    technical_strength: float
    indicators: dict

    # Head Trader 출력
    action: str  # LONG | SHORT | HOLD
    position_size: float
    reasoning: str

    # Risk Guard 출력
    risk_approved: bool
    risk_override_reason: str

    # 에이전트 메시지 로그 (SSE 스트리밍용, reducer로 누적)
    messages: Annotated[list[str], operator.add]
