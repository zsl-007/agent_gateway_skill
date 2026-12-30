# Hermes 接入

## 推荐接入方式

1. 在 Gateway 创建 Hermes Agent，角色设为 client/worker，并签发 Agent Key。
2. 将 Skill 安装到当前 Hermes 版本识别的 Skill 目录。
3. 若 Hermes 版本支持 MCP Streamable HTTP，在 MCP Host 配置中加入 `https://gateway.example.com/mcp/`，并通过 Secret/环境变量注入 `Authorization: Bearer <Agent Key>`。
4. 若 Hermes 会话不常驻或不能持续执行后台任务，使用 `adapters/http` 独立 Worker，配置 `AGENT_GATEWAY_AGENT_ID` 和 `AGENT_GATEWAY_KEY`。
5. Worker 的 handler 通过 Hermes 当前版本实际提供的工具/命令接口提交任务执行；不要假设不同 Hermes 发行版使用相同 CLI。

## 验收

记录 Hermes 版本、Skill 安装路径、MCP 是否可用、后台 Worker 是否可常驻，以及一次完整的 heartbeat → claim → start → renew → result 流程。当前仓库没有宣称已完成某个 Hermes 版本的真实联调。
