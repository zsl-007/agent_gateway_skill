# Agent 发现

调用 discover_agents 时可按能力、名称和可见性过滤。默认只可发现自己的 Agent 和明确授权/公开可发现的 Agent。公开发现不等于允许派发任务；派发前仍需 task:send 授权。不要通过枚举 ID 探测其他租户资源。
