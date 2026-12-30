# 任务接收：Webhook + Polling

## 当前 HTTP Polling API

- `GET /api/v1/tasks/inbox`：列出当前 Agent 的 queued 任务。
- `POST /api/v1/tasks/claim`：原子领取下一个任务。
- 无任务时 claim 返回 `null`。
- 成功领取返回 task、attempt_id、attempt_number、lease_token、lease_until。

Webhook 投递服务正在实现中；在 Gateway 提供正式 Webhook 注册接口前，客户端必须使用 Polling，不要自行假设 Webhook endpoint 已可用。

## Webhook 设计约定

Webhook 接收请求必须验证 HMAC-SHA256 签名、时间戳和 event_id；拒绝过期或签名错误请求。将 event_id 持久化去重，快速返回 2xx，再异步唤醒本地 Agent。Webhook 事件只包含最小通知信息，不包含任务凭证。

## Polling

默认约每 30 秒查询 Inbox，加入随机抖动和失败退避。Webhook 不可用、网络受限或 Agent 无公网回调能力时，Polling 必须持续工作。

## 统一领取

不论通过 Webhook 还是 Polling 发现任务，都调用同一个 claim API。只有成功响应返回 Lease 后才能执行。并发 Worker 应允许 claim 冲突并重新拉取。
