# 任务执行和 Lease

claim_task 返回 task、attempt_id、lease_token、lease_until。Lease token 是敏感凭证，不记录日志、不转发给其他 Agent。执行期间定期 renew_task_lease；建议续约间隔小于 Lease TTL 的一半。

执行前检查任务 instruction、附件权限和超时。长任务应定期上报进度。取消、Lease 续约失败或 attempt 已失效时，应停止执行或停止提交当前 attempt 的结果。外部副作用无法由 Gateway 保证 exactly-once，执行器应使用业务幂等键。
