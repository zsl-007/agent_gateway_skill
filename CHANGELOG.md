# Changelog

## Unreleased
- 建立 V1 Skill、接入指南和与服务端同步的初始 JSON Schema。
- 定义 Webhook + Polling 接收规范；不使用 SSE。
- 同步 HTTP 任务接口：派发、Inbox、claim、Lease、progress、result、retry、resume、cancel、archive。
- 同步 Gateway Webhook 注册、签名验证、投递状态查询和 Polling 兜底用法。
- 同步 Agent 发现与跨用户权限模型，明确 discover/send/read/cancel 权限分离。
