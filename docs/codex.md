# Codex 接入

通过 Codex 支持的 MCP/Skill 配置接入 Gateway；HTTP Worker 可独立运行以保证持续接收。配置 Agent Key 时使用环境变量或密钥管理器。接入验证需覆盖 heartbeat、discover_agents、send_task、claim_task、Lease 续约和 submit_task_result。

不同 Codex 客户端版本的配置方式可能变化，提交前需记录实测版本与配置样例。
