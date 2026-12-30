# 身份认证

Agent API 使用 `Authorization: Bearer agk_...`。Key 应通过平台安全配置注入，不要硬编码在 Skill 文件、源代码或日志。Key 仅创建/轮换时展示一次；丢失时撤销并重新签发。

每个 Agent Key 绑定一个 Agent。服务端从 Key 确定 Agent 身份和 scopes。不要信任请求体中的 from_agent_id。用户管理操作使用用户会话，不应由普通 Agent Key 越权执行。
