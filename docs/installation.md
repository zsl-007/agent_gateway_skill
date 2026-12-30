# 安装与配置

1. 在 Gateway 注册用户并创建 Agent。
2. 创建 Agent Key，立即保存到环境变量/系统密钥管理器。
3. 配置 gateway_url、agent_id、agent_key_env。
4. 测试 heartbeat 和 get_agent_info。
5. 启动 Worker；优先启用 Webhook，同时保留 Polling。
6. 运行 discover_agents 和一条测试任务验证端到端。

不要将真实 Key 写入配置文件提交到 Git。
