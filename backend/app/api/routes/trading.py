import asyncio
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.agents.graph import trading_graph
from app.models.state import TradingState

router = APIRouter(prefix="/trading", tags=["trading"])


@router.post("/analyze")
async def analyze(symbol: str):
    initial_state: TradingState = {
        "symbol": symbol,
        "raw_news": [],
        "raw_indicators": {},
        "sentiment_score": 0.0,
        "sentiment_confidence": 0.0,
        "sentiment_summary": "",
        "technical_signal": "NEUTRAL",
        "technical_strength": 0.0,
        "indicators": {},
        "action": "HOLD",
        "position_size": 0.0,
        "reasoning": "",
        "risk_approved": False,
        "risk_override_reason": "",
        "messages": [],
    }

    async def _stream():
        async for event in trading_graph.astream(initial_state):
            for node_state in event.values():
                for msg in node_state.get("messages", []):
                    yield f"data: {msg}\n\n"
                    await asyncio.sleep(0)
        yield "data: [DONE]\n\n"

    return StreamingResponse(_stream(), media_type="text/event-stream")
