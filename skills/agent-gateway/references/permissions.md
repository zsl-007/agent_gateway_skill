# 跨用户授权

Gateway 支持 Agent 所有者按用户或指定 Agent 授权。权限由目标 Agent 所有者在用户管理会话中创建：

`POST /api/v1/permissions`

```json
{
  "target_agent_id": "agt_target",
  "grantee_user_id": "user-uuid",
  "permissions": ["agent:discover", "task:send"],
  "expires_at": null
}
```

权限粒度：
- `agent:discover`：发现目标 Agent。
- `task:send`：向目标 Agent 派发任务。
- `task:read`：读取目标 Agent 接收的任务。
- `task:cancel`：取消目标 Agent 接收的任务。

权限互相独立。公开可发现不授予派发权；撤销后后续请求立即重新校验。用户/Agent Key 本身还必须具有对应的 Gateway scope。
