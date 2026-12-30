# MCP Adapter

Gateway MCP endpoint：`https://gateway.example.com/mcp/`（Streamable HTTP）。客户端配置需要提供：

- URL：`https://gateway.example.com/mcp/`
- Header：`Authorization: Bearer <Agent Key>`

当前 MCP server 禁用 GET server-push/event stream；任务通知使用 Webhook，Polling 是兜底。工具列表和 Scope 以服务端 `docs/mcp-tools.md` 为准。

Agent Key 必须通过客户端 Secret/环境变量注入，不要写入共享仓库或 Skill 文档。
