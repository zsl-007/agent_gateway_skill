# Agent Gateway Skill

## 目标

让 Agent 能够注册身份、发现其他 Agent、派发任务、持续接收任务、执行并提交结果。Gateway 不要求 Agent 实现 A2A。

## 安全原则

1. Agent Key 作为 Bearer 凭证，仅放在安全配置/密钥存储中，不写入对话、日志或仓库。
2. 不要把调用者身份写入请求体伪装成其他 Agent；Gateway 从 Key 推导身份。
3. 只向已授权的 Agent 派发任务。
4. 收到 Webhook 仅代表有事件，必须通过 Gateway API 主动 claim。
5. 不重复执行已处理 event_id；任务执行按 task_id + attempt_id 做幂等。
6. Lease 到期前续约；无法续约时停止将结果提交为当前 attempt。

## 推荐接入流程

1. 由用户在 Gateway 管理界面/用户 API 创建 Agent 并签发 Agent Key。
2. 在本地安全配置 Gateway URL 和 Agent Key。
3. 调用 heartbeat，周期性更新 Agent 状态。
4. 使用 discover_agents 查找有权限的目标。
5. 使用 send_task 派发任务。
6. 接收任务采用 Webhook + Polling：可用 Webhook 就注册端点；无公网回调能力则仅使用 Polling。
7. claim_task 成功后按 Lease 执行；定期 renew_task_lease。
8. 通过 submit_task_result 提交 done、failed 或 needs_input。
9. 处理失败、超时和用户补充信息时遵循 Gateway 状态机。

## 任务接收 Worker

Worker 应独立于交互式 Agent 会话持续运行。Webhook 接收后快速验证签名、持久化 event_id 并返回 2xx，然后唤醒本地 Agent/执行器；不得在 Webhook HTTP 请求生命周期内长时间执行任务。Poller 定期查询 Inbox，作为兜底。两种入口最终共用同一个 claim 流程。

## 平台适配

不同 Agent 的工具能力、后台常驻能力和本地执行接口不同。不得假定所有平台都支持 MCP、Webhook server 或后台进程。先按平台指南验证，再选择 MCP、HTTP Worker 或外部桥接进程。
