# 结果提交

当前 HTTP API：`POST /api/v1/tasks/{task_id}/result`。必须提交 claim 响应中的 `attempt_id` 和 `lease_token`。

结果状态：

- done：提供 result。
- failed：提供 error.code 和 error.message。
- needs_input：提供 input_request.question 和 required。

相同 attempt 的相同结果可安全重试；同一 attempt 提交不同结果会返回冲突。旧 attempt 不能覆盖新 attempt 的结果。

发送方可在 needs_input 后调用 `POST /api/v1/tasks/{task_id}/resume`，提交 `input_response` 后任务重新进入 queued。发送方也可调用 retry 重新排队 failed 任务，仍受 max_attempts 限制。
