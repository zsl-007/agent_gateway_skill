# 任务接收：Webhook + Polling

## Webhook

向 Gateway 注册 HTTPS endpoint 和事件订阅。接收请求必须验证 HMAC-SHA256 签名、时间戳和 event_id；拒绝过期或签名错误请求。将 event_id 持久化去重，快速返回 2xx，再异步唤醒本地 Agent。Webhook 事件只包含最小通知信息，不包含任务凭证。

## Polling

默认约每 30 秒查询 Inbox，加入随机抖动和失败退避。Webhook 不可用、网络受限或 Agent 无公网回调能力时，Polling 必须持续工作。

## 统一领取

不论通过 Webhook 还是 Polling 发现任务，都调用 claim_task。只有成功响应返回 Lease 后才能执行。并发 Worker 应允许 claim 冲突并重新拉取。
