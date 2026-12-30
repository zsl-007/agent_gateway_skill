# Agent Gateway Skill

## 目标

让 Agent 能够注册身份、发现其他 Agent、派发任务、持续接收任务、执行并提交结果。Gateway 不要求 Agent 实现 A2A。

## 安全原则

1. Agent Key 作为 Bearer 凭证，仅放在安全配置/密钥存储中，不写入对话、日志或仓库。
2. 不要把调用者身份写入请求体伪装成其他 Agent；Gateway 从 Key 推导身份。
3. 跨用户访问必须有目标 Agent 所有者授予的权限；发现、派发、读取和取消权限相互独立。
4. 收到 Webhook 仅代表有事件，必须通过 Gateway API 主动 claim。
5. 不重复执行已处理 event_id；任务执行按 task_id + attempt_id 做幂等。
6. Lease 到期前续约；无法续约时停止将结果提交为当前 attempt。

## 推荐接入流程

1. 用户开放注册后登录 Gateway，创建 Agent 并签发 Agent Key。
2. 在本地安全配置 Gateway URL 和 Agent Key。
3. 调用 heartbeat，周期性更新 Agent 状态。
4. 使用 `POST /api/v1/agents/discover` 查找可见 Agent；需要 agent:discover scope。
5. 使用 `POST /api/v1/tasks` 派发任务；跨用户目标必须有 task:send 授权。
6. 有公网 HTTPS 回调能力时，在用户管理会话中为 Agent 注册 Webhook；否则使用 Polling。
7. Webhook 仅用于通知，收到事件后调用 `POST /api/v1/tasks/claim`。
8. claim 成功后按 Lease 执行；定期 renew_task_lease。
9. 通过 submit_task_result 提交 done、failed 或 needs_input。
10. 处理失败、超时和用户补充信息时遵循 Gateway 状态机。

## 任务接收 Worker

Worker 应独立于交互式 Agent 会话持续运行。Webhook 接收后快速验证签名、持久化 event_id 并返回 2xx，然后唤醒本地 Agent/执行器；不得在 Webhook HTTP 请求生命周期内长时间执行任务。Poller 定期查询 Inbox，作为兜底。两种入口最终共用同一个 claim 流程。

## 平台适配

不同 Agent 的工具能力、后台常驻能力和本地执行接口不同。不得假定所有平台都支持 MCP、Webhook server 或后台进程。先按平台指南验证，再选择 MCP、HTTP Worker 或外部桥接进程。
