# Claude Code 接入

使用兼容的 Skill 说明和 MCP Streamable HTTP 配置接入 Gateway。若客户端不能持续监听任务，使用独立 Worker 轮询并将任务交给 Claude Code 执行。不得假定交互式会话具备公网 Webhook 接收能力。
