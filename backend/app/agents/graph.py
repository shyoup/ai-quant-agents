from langgraph.graph import StateGraph, END
from app.models.state import TradingState
from app.agents import data_analyst, quant_engineer, head_trader, risk_guard


def _route_after_risk(state: TradingState) -> str:
    # Risk Guard가 BLOCK하면 Head Trader 재검토로 라우팅
    # 무한 루프 방지: 실제 구현 시 retry 횟수 State에 추적 필요
    return "end" if state["risk_approved"] else "head_trader"


def build_graph() -> StateGraph:
    graph = StateGraph(TradingState)

    graph.add_node("data_analyst", data_analyst.run)
    graph.add_node("quant_engineer", quant_engineer.run)
    graph.add_node("head_trader", head_trader.run)
    graph.add_node("risk_guard", risk_guard.run)

    graph.set_entry_point("data_analyst")
    graph.add_edge("data_analyst", "quant_engineer")
    graph.add_edge("quant_engineer", "head_trader")
    graph.add_edge("head_trader", "risk_guard")
    graph.add_conditional_edges(
        "risk_guard",
        _route_after_risk,
        {"end": END, "head_trader": "head_trader"},
    )

    return graph.compile()


trading_graph = build_graph()
