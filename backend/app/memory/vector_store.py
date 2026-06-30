import math
import chromadb
from app.core.config import settings
from app.models.state import TradingState

_client = chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
_collection = _client.get_or_create_collection("trade_memory")

# 시간 감쇠율: 값이 클수록 오래된 기록의 가중치가 빠르게 떨어짐
# 단기 트레이딩: 0.1 / 장기 포지션: 0.01
_DECAY_LAMBDA = 0.05


async def search_similar_trades(state: TradingState, top_k: int = 5) -> list[dict]:
    query = f"{state['symbol']} sentiment:{state['sentiment_score']:.1f} signal:{state['technical_signal']}"

    results = _collection.query(
        query_texts=[query],
        n_results=top_k * 2,  # time-decay 후 재정렬을 위해 여유 있게 조회
        include=["documents", "metadatas", "distances"],
    )

    docs = results["documents"][0]
    if not docs:
        return []

    scored = []
    for doc, meta, dist in zip(docs, results["metadatas"][0], results["distances"][0]):
        days_ago = meta.get("days_ago", 0)
        semantic_score = 1.0 - dist  # cosine distance → similarity
        time_decay = math.exp(-_DECAY_LAMBDA * days_ago)
        scored.append({"summary": doc, "score": semantic_score * time_decay, "meta": meta})

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]


async def save_trade(symbol: str, action: str, reasoning: str, pnl: float, days_ago: int = 0) -> None:
    _collection.add(
        documents=[f"{symbol}: {action} — {reasoning}"],
        metadatas=[{"symbol": symbol, "action": action, "pnl": pnl, "days_ago": days_ago}],
        ids=[f"{symbol}_{action}_{days_ago}_{hash(reasoning) % 10000}"],
    )
