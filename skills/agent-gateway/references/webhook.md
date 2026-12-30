# Webhook 签名与接收

Gateway 使用 HMAC-SHA256 签名请求。请求头：

- `X-Agent-Gateway-Event-Id`
- `X-Agent-Gateway-Timestamp`（Unix 秒）
- `X-Agent-Gateway-Signature: v1=<hex>`

签名串：`{timestamp}.{raw_request_body}`；使用 HMAC-SHA256。验证必须使用原始 body 字节和恒定时间比较，并建议拒绝时间偏差超过 300 秒的请求。event_id 必须持久化去重。

Webhook secret 由 Gateway 创建端点时只返回一次；保存在安全配置中，绝不写入日志或仓库。端点必须使用 HTTPS。接收方快速返回 2xx，然后异步处理，不要在请求线程中执行长任务。

事件仅代表有任务状态变化，不代表任务已经领取。收到 `task.available` 后必须调用 claim API；如果无任务或其他 Worker 已领取，正常忽略该通知。
