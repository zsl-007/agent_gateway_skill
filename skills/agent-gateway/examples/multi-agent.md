# 多 Agent 协作示例

协调 Agent 发现有权限的专业 Agent，分别派发带独立幂等键的任务；通过 task_id 跟踪结果，汇总前校验状态和来源。V1 不提供工作流原子性或 exactly-once 外部副作用保证。
