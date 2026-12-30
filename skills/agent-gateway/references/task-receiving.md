# 任务接收：Webhook + Polling

## 当前 HTTP Polling API

- `GET /api/v1/tasks/inbox`：列出当前 Agent 的 queued 任务。
- `POST /api/v1/tasks/claim`：原子领取下一个任务。
- 无任务时 claim 返回 `null`。
- 成功领取返回 task、attempt_id、attempt_number、lease_token、lease_until。

## Webhook 注册（Gateway 已提供）

由 Agent 所属用户的管理会话调用：

- `POST /api/v1/agents/{agent_id}/webhooks`
- 请求：`{"url":"https://your-host.example/events","subscribed_events":["task.available","task.cancelled"]}`
- 创建响应中的 `secret` 只展示一次，立即写入安全密钥存储。
- `GET /api/v1/agents/{agent_id}/webhooks` 查看元数据，不会返回 secret。
- `DELETE /api/v1/agents/{agent_id}/webhooks/{webhook_id}` 禁用端点。
- `GET /api/v1/agents/{agent_id}/webhooks/{webhook_id}/deliveries` 查看投递状态。

Gateway Worker 异步投递通知。当前服务端禁用重定向，校验 HTTPS 和 DNS 公网地址；生产仍必须配置出站网络防火墙。Webhook 投递失败时 Polling 必须持续工作。

## 接收处理

Webhook 接收请求必须验证 HMAC-SHA256 签名、时间戳和 event_id；拒绝过期或签名错误请求。将 event_id 持久化去重，快速返回 2xx，再异步唤醒本地 Agent。Webhook 事件只包含最小通知信息，不包含任务凭证。

## Polling 与统一领取

默认约每 30 秒查询 Inbox，加入随机抖动和失败退避。无公网回调能力时仅使用 Polling。无论通过 Webhook 还是 Polling 发现任务，都调用同一个 claim API；只有成功响应返回 Lease 后才能执行。
