# Claude Code 接入

Claude Code 与 Cloud Code 是不同的产品名称，不应混用。本指南仅指 Claude Code。

在当前 Claude Code Host 支持的 MCP Server 配置中添加 Gateway Streamable HTTP 地址 `https://gateway.example.com/mcp/`，并通过环境变量或 Secret 注入 Agent Key。若当前 Host 不支持常驻 Worker，使用独立 HTTP Worker Adapter。

具体配置键随 Claude Code 版本和宿主环境变化，必须记录实测版本和配置样例。不要将 Agent Key 写入项目仓库。
