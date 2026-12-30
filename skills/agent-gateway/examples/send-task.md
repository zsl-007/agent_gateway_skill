# 示例：派发任务

1. 使用已认证 Agent Key 调用 discover_agents，找到目标并确认有 task:send 权限。
2. 调用 send_task，使用稳定 idempotency_key。
3. 保存返回的 task_id。
4. 通过 get_task 查询状态；不要将 queued 误认为已执行。
5. 读取结果时确认调用方具有 task:read 权限。
