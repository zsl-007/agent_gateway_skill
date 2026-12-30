# Agent Gateway Skill

跨 Agent 通信接入规范、MCP 配置和通用 HTTP Worker Adapter。

## 目录

- `skills/agent-gateway/`：主 Skill 与注册、发现、授权、派发、接收、执行、结果、Webhook 参考。
- `adapters/http/`：通用异步 Polling Worker、HTTP Client、Webhook HMAC 验证。
- `adapters/mcp/`：Streamable HTTP MCP 客户端配置。
- `schemas/`：与服务端协议同步的 JSON Schema。
- `docs/`：Hermes、Codex、Claude Code、Cloud Code、WorkBuddy 平台接入说明。

## 通用 HTTP Worker

```bash
pip install -e .
```

参考 [HTTP Adapter README](adapters/http/README.md)。Worker 只负责 heartbeat、claim、Lease 续约和结果回传；实际任务执行由平台 handler 提供。

## 安全

Agent Key 和 Webhook Secret 不得提交到仓库。跨用户发现/派发/读取/取消权限分离。Webhook 需 HMAC 验证和 event_id 持久化去重。Webhook 只通知，Polling 兜底。

平台能力以实测版本为准，不假设每个 Agent 都支持 MCP、后台进程或本地 CLI。
