import asyncio
import redis.asyncio as aioredis
from app.core.config import settings

_STREAM_KEY = "market:data"
_CONSUMER_GROUP = "ai-engine"
_CONSUMER_NAME = "worker-1"


async def start() -> None:
    r = aioredis.from_url(settings.redis_url)

    try:
        await r.xgroup_create(_STREAM_KEY, _CONSUMER_GROUP, id="0", mkstream=True)
    except Exception:
        pass  # Consumer Group already exists

    while True:
        entries = await r.xreadgroup(
            _CONSUMER_GROUP, _CONSUMER_NAME, {_STREAM_KEY: ">"}, count=10, block=5000
        )
        for _, messages in entries or []:
            for msg_id, data in messages:
                await _process(data)
                await r.xack(_STREAM_KEY, _CONSUMER_GROUP, msg_id)


async def _process(data: dict) -> None:
    # TODO: 수신 데이터를 파싱하여 trading_graph.ainvoke() 호출
    print(f"[Worker] Received: {data}")
