from langchain_anthropic import ChatAnthropic
from app.models.state import TradingState
from app.models.schemas import SentimentOutput

_model = ChatAnthropic(model="claude-haiku-4-5").with_structured_output(SentimentOutput)

_SYSTEM_PROMPT = """You are a financial sentiment analyst.
Analyze the provided news articles and return a sentiment score between -1.0 (extremely bearish) and 1.0 (extremely bullish)."""


async def run(state: TradingState) -> dict:
    news_text = "\n".join(state["raw_news"]) or "No news available."
    result: SentimentOutput = await _model.ainvoke([
        {"role": "system", "content": _SYSTEM_PROMPT},
        {"role": "user", "content": f"Analyze sentiment for {state['symbol']}:\n{news_text}"},
    ])
    return {
        "sentiment_score": result.sentiment_score,
        "sentiment_confidence": result.confidence,
        "sentiment_summary": result.summary,
        "messages": [f"[Data Analyst] Sentiment: {result.sentiment_score:+.2f} | {result.summary}"],
    }
