# WorkBuddy 接入

WorkBuddy 的运行形态、MCP 能力和自动化入口必须以目标部署版本实测为准。

## 推荐接入方式

1. 在 Gateway 创建 WorkBuddy Agent 并签发 Agent Key。
2. 如果当前 WorkBuddy 版本支持 MCP Streamable HTTP，按平台实际配置方式连接 `https://gateway.example.com/mcp/`。
3. 如果 WorkBuddy 不支持 MCP 或不能持续运行后台 Worker，使用独立 HTTP Worker Adapter 通过 Polling 领取任务。
4. Adapter 的任务 handler 再调用 WorkBuddy 实际开放的自动化/命令/API 能力；不得假设存在某个未验证的 CLI 或本地 HTTP API。

## 验收

记录产品版本、部署形态、MCP 支持情况、后台进程能力、可调用执行接口和人工确认要求。至少通过一条端到端任务并验证 Lease、结果回传和任务幂等。
