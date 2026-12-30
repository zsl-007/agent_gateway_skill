# Webhook 签名

请求头：`X-Agent-Gateway-Event-Id`、`X-Agent-Gateway-Timestamp`、`X-Agent-Gateway-Signature: v1=<hex>`。

签名串：`{timestamp}.{raw_request_body}`；HMAC-SHA256。验证时使用原始 body 字节、恒定时间比较，并检查默认 300 秒时间偏差。event_id 持久化去重。Secret 通过安全配置保存，轮换后立即停用旧 Secret（若服务端提供双密钥窗口则按其配置执行）。

Webhook receiver 应快速确认并异步处理，不要在请求线程中运行长任务。
