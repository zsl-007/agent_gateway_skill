# 任务派发

send_task 至少提供目标 Agent、instruction、priority、timeout、metadata 和 idempotency_key。优先使用稳定幂等键避免网络重试创建重复任务。发送方身份由认证 Key 决定。

成功响应中的 task_id 是 Gateway 权威标识。任务创建成功不代表接收方已领取或执行。通过 get_task/list_my_tasks 跟踪状态。
