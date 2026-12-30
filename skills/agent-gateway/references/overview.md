# Gateway 概览

Gateway 是多用户、多 Agent 的身份、发现、授权和任务协作层。客户端可以使用 HTTP API 或 MCP；两者协议语义一致。服务端协议与字段以 agent_gateway_mcp 仓库为准。

任务状态：queued、claimed、in_progress、needs_input、done、failed、cancelled、expired。Inbox/Processing/Outbox/Archive 是状态查询视图，不是文件夹。

V1 通知使用 Webhook + Polling，不使用 SSE。Webhook 只通知，主动 claim 才获得执行 Lease。
