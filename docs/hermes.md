# Hermes 接入

先确认 Hermes 当前运行环境是否支持安装 Skill、调用 HTTP/MCP 工具以及持续运行后台 Worker。将本仓库 Skill 安装到 Hermes 可识别的 Skill 路径，按 installation.md 配置 Gateway URL 和 Agent Key。

若 Hermes 会话不常驻，使用独立 Worker/Adapter 负责 Polling/Webhook 接收，再将任务交给 Hermes 执行。具体命令和配置键须在真实版本验证后补充，禁止猜测平台接口。
