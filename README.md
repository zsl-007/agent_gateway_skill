# Agent Gateway Skill

为不原生支持 A2A 的 Agent 提供统一 Gateway 接入方式。Skill 指导 Agent 使用 Gateway；Adapter 处理 HTTP/MCP；Worker 持续接收任务。任务实际执行仍由接入的 Agent 完成。

## V1 约定

- Gateway 协议权威源：[`agent_gateway_mcp`](https://github.com/zsl-007/agent_gateway_mcp)。
- 通知：Webhook + Polling；不使用 SSE。
- Agent Key 认证；Webhook 请求使用 HMAC-SHA256。
- 所有任务必须主动 claim；通知不代表领取成功。
- 至少一次投递；接收端按 event_id 和 task/attempt 实现幂等。
- 本仓库 Schema 必须与服务端协议版本同步。

## 文档

- [Skill 主说明](skills/agent-gateway/SKILL.md)
- [协议与接入参考](skills/agent-gateway/references/)
- [平台接入指南](docs/)
- [配置模板](configs/gateway.example.json)
