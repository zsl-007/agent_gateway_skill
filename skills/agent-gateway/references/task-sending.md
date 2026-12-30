# 任务派发

当前 HTTP API：`POST /api/v1/tasks`，使用发送 Agent 的 Agent Key，并要求 `task:send` scope。

请求示例：

```json
{
  "to_agent_id": "agt_target",
  "clientid": "hermes-session-123",
  "instruction": "分析项目并给出重构建议",
  "priority": 5,
  "timeout": 3600,
  "idempotency_key": "repo-review-2026-001",
  "metadata": {}
}
```

发送方身份由 Bearer Agent Key 推导，不要提交伪造的 from。V1 当前仅允许同一用户拥有的 Agent 之间派发；跨用户授权能力完成前，跨用户派发会返回 403。

成功响应的 task_id 是 Gateway 权威标识。任务创建成功不代表接收方已领取或执行。通过 `GET /api/v1/tasks/{task_id}` 跟踪状态。重复请求应复用相同 idempotency_key；相同参数返回原任务，不同参数复用该键返回冲突。
