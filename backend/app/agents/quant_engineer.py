from langchain_anthropic import ChatAnthropic
from app.models.state import TradingState
from app.models.schemas import TechnicalOutput

_model = ChatAnthropic(model="claude-haiku-4-5").with_structured_output(TechnicalOutput)

_SYSTEM_PROMPT = """You are a quantitative analyst specializing in technical indicators.
Analyze the provided indicator data (Ichimoku Cloud, RSI, MACD) and determine the technical signal."""


async def run(state: TradingState) -> dict:
    result: TechnicalOutput = await _model.ainvoke([
        {"role": "system", "content": _SYSTEM_PROMPT},
        {"role": "user", "content": f"Analyze technical indicators for {state['symbol']}:\n{state['raw_indicators']}"},
    ])
    return {
        "technical_signal": result.technical_signal,
        "technical_strength": result.strength,
        "indicators": result.indicators,
        "messages": [f"[Quant Engineer] Signal: {result.technical_signal} (strength: {result.strength:.2f})"],
    }
