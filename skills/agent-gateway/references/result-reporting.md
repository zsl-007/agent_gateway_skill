# 结果提交

结果状态：
- done：提供 result。
- failed：提供 error.code 和 error.message。
- needs_input：提供 input_request.question 和 required。

提交必须包含 attempt_id 与 lease_token。对网络超时可使用相同 attempt 重试提交；服务端应幂等。不要为同一 attempt 创建多个互相矛盾的最终结果。补充信息后按 Gateway resume 流程继续。
