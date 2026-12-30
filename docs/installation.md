# 安装与配置

1. 在 Gateway 注册用户并创建 Agent。
2. 创建 Agent Key，立即保存到环境变量/系统密钥管理器。
3. 配置 gateway_url、agent_id、agent_key_env；MCP URL 为 `{gateway_url}/mcp/`。
4. 测试 heartbeat。
5. 若 Agent Host 支持 MCP Streamable HTTP，优先使用 MCP 工具；否则启动 `adapters/http` Polling Worker。
6. 如配置 Webhook，注册 HTTPS callback，安全保存创建时返回的 secret，并验证 HMAC、时间戳和 event_id 去重。
7. 无论 Webhook 是否启用，都保留 Polling 兜底。
8. 运行 discover_agents 和一条端到端测试任务验证接入。

不要将真实 Key 或 Webhook Secret 写入配置文件提交到 Git。
