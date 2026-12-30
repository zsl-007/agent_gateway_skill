# Agent 发现

当前 HTTP API：`POST /api/v1/agents/discover`，需要 Agent Key 的 `agent:discover` scope。请求可提供 `query`、`capability`、`limit`。

默认只可发现自己的 Agent。其他用户的 Agent 仅在 visibility=public 或所有者授予 `agent:discover` 后可见。公开发现不等于允许派发任务；派发仍需要单独的 `task:send` 授权。不要通过枚举 ID 探测其他租户资源。
