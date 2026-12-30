# HTTP Worker Adapter

此 Adapter 提供通用 Polling Worker，不负责实际任务执行。调用方传入异步 handler，handler 接收 Gateway Task 字典并返回结果。

依赖：Python 3.12+、httpx。

```python
import asyncio
import os
from adapters.http.client import GatewayClient
from adapters.http.worker import run_polling_worker


async def execute(task: dict) -> dict:
    # 在这里调用当前 Agent 平台的真实执行能力。
    # 不要假设 Hermes/Codex/WorkBuddy 有相同的本地命令或后台接口。
    return {"status": "done", "result": {"message": "task completed"}}


async def main():
    client = GatewayClient(
        base_url="https://gateway.example.com",
        agent_key=os.environ["AGENT_GATEWAY_KEY"],
        agent_id=os.environ["AGENT_GATEWAY_AGENT_ID"],
    )
    try:
        await run_polling_worker(client, execute)
    finally:
        await client.close()


asyncio.run(main())
```

Worker 会 heartbeat、claim、start、续约 Lease、执行 handler 并提交结果。没有任务时按 poll interval 加 jitter 等待；失败时指数退避。生产 handler 应实现业务幂等，避免外部副作用重复。

Webhook 签名验证函数见 `webhook.py`。接收端还必须持久化 event_id 去重，快速返回 2xx，再异步唤醒 Worker。Webhook 不可用时 Polling 必须继续运行。
