from langchain_anthropic import ChatAnthropic
from app.models.state import TradingState
from app.models.schemas import TraderOutput
from app.memory.vector_store import search_similar_trades

_model = ChatAnthropic(model="claude-sonnet-4-6").with_structured_output(TraderOutput)

_SYSTEM_PROMPT = """You are the Head Trader. Synthesize the sentiment analysis and technical signals,
consult historical trade memory, and make the final trading decision (LONG/SHORT/HOLD) with position sizing."""


async def run(state: TradingState) -> dict:
    past_trades = await search_similar_trades(state)
    memory_ctx = "\n".join(t["summary"] for t in past_trades) if past_trades else "No relevant past trades found."

    result: TraderOutput = await _model.ainvoke([
        {"role": "system", "content": _SYSTEM_PROMPT},
        {"role": "user", "content": (
            f"Symbol: {state['symbol']}\n"
            f"Sentiment: {state['sentiment_score']:+.2f} (confidence: {state['sentiment_confidence']:.2f})\n"
            f"Summary: {state['sentiment_summary']}\n"
            f"Technical: {state['technical_signal']} (strength: {state['technical_strength']:.2f})\n\n"
            f"Relevant past trades:\n{memory_ctx}"
        )},
    ])
    return {
        "action": result.action,
        "position_size": result.position_size,
        "reasoning": result.reasoning,
        "messages": [f"[Head Trader] {result.action} @ {result.position_size:.0%} — {result.reasoning[:120]}"],
    }
