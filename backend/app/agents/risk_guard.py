from app.models.state import TradingState

_MAX_POSITION_SIZE = 0.5   # 최대 50%
_MAX_RETRY_COUNT = 2       # Head Trader 재검토 최대 횟수


async def run(state: TradingState) -> dict:
    reasons: list[str] = []

    if state["position_size"] > _MAX_POSITION_SIZE:
        reasons.append(f"position_size {state['position_size']:.0%} > max {_MAX_POSITION_SIZE:.0%}")

    # TODO: 실시간 포지션 연동 후 Max Drawdown 체크 추가

    approved = len(reasons) == 0
    override_reason = "; ".join(reasons)

    return {
        "risk_approved": approved,
        "risk_override_reason": override_reason,
        "messages": [
            f"[Risk Guard] {'APPROVED' if approved else 'BLOCKED — ' + override_reason}"
        ],
    }
