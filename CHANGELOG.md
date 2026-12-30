# Changelog

## Unreleased
- 建立 V1 Skill、接入指南和与服务端同步的初始 JSON Schema。
- 定义 Webhook + Polling 接收规范；不使用 SSE。
- 同步当前 HTTP 任务接口：派发、Inbox、claim、Lease、progress、result、retry、resume、cancel、archive。
- 明确 Webhook 服务端未交付前以 Polling 为实际可用接收方式。
