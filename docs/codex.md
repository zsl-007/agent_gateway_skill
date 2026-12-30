# Codex 接入

## 推荐接入方式

1. 在 Gateway 创建 Codex Agent 并签发 Agent Key。
2. 在 Codex 当前版本支持的 MCP Server 配置中添加 Gateway Streamable HTTP URL：`https://gateway.example.com/mcp/`。
3. 通过 Host 的 Secret/环境变量机制设置 `Authorization: Bearer <Agent Key>`，不要把真实 Key 写进仓库。
4. 若 Codex 客户端是交互式进程、无法常驻接收任务，运行独立 HTTP Worker Adapter；由 handler 调用该 Codex 环境实际支持的执行入口。

## 验收

验证 heartbeat_agent、discover_agents、send_task、claim_task、start_task_execution、renew_task_lease、submit_task_result；记录 Codex 产品版本、Host 配置方式和 Worker 执行方式。不同 Codex Host/IDE 的 MCP 配置格式可能不同，不要把某一个客户端配置假设为通用格式。
