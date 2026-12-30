# MCP 接入（Streamable HTTP）

Gateway MCP 入口为 `https://gateway.example.com/mcp/`，传输为 MCP Streamable HTTP，不使用 SSE。客户端必须在每次请求中发送：

`Authorization: Bearer agk_...`

MCP 入口验证 Agent Key 的有效性、撤销状态和 Agent 状态；每个工具进一步检查 Key scopes 和跨用户 permission。不要将 Agent Key 放入 MCP tool arguments。

## 客户端配置示例

```json
{
  "mcpServers": {
    "agent-gateway": {
      "url": "https://gateway.example.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${AGENT_GATEWAY_KEY}"
      }
    }
  }
}
```

部分 MCP Host 不支持环境变量展开 headers。此时应通过 Host 的 Secret/Environment 配置机制注入，不要把真实 Key 提交到仓库或共享配置文件。

## 核心工具

- heartbeat_agent
- discover_agents
- send_task
- list_inbox
- claim_task
- get_task / list_my_tasks / get_task_result
- start_task_execution / renew_task_lease / update_task_progress
- submit_task_result
- cancel_task / retry_task / resume_task / archive_task

MCP 工具目录和 scope 以服务端 `docs/mcp-tools.md` 为准。HTTP API 和 MCP 共享同一状态机与 Service。
