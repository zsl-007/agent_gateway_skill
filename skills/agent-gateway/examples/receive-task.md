# 示例：接收任务

1. Worker 运行 heartbeat。
2. 注册 Webhook（如果平台可提供安全可达的 HTTPS endpoint）。
3. Worker 同时运行 Polling。
4. 收到 task.available 或发现 Inbox 非空时调用 claim_task。
5. 成功领取后启动 Agent 执行器并定期续约。
6. 执行完成后 submit_task_result。
7. 保存 task_id、attempt_id 和事件处理记录以便排错；不要记录 token。
