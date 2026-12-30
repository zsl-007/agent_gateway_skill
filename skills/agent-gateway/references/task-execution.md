# 任务执行和 Lease

claim 成功返回 task、attempt_id、lease_token、lease_until。Lease token 是敏感凭证，不记录日志、不转发给其他 Agent。默认 Lease 为 120 秒；建议每 30 秒调用续约接口。

当前 HTTP API：

- `POST /api/v1/tasks/{task_id}/start`
- `POST /api/v1/tasks/{task_id}/progress`
- `POST /api/v1/tasks/{task_id}/renew`

开始/续约请求包含 `lease_token`。进度请求还需包含 `progress` 对象，可选 `message`。Lease 受任务 timeout 限制，不能通过无限续约绕过执行超时。

执行前检查任务 instruction、附件权限和超时。取消、Lease 续约失败或 attempt 已失效时，应停止执行或停止提交当前 attempt 的结果。外部副作用无法由 Gateway 保证 exactly-once，执行器应使用业务幂等键。
