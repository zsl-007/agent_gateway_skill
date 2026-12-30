# WorkBuddy 接入

必须在目标 WorkBuddy 版本和部署环境实测 MCP、后台常驻、命令执行及本地 HTTP 服务能力。若不能运行 Worker 或提供公网回调，使用独立 HTTP Worker Adapter 通过 Polling 接收任务，再调用 WorkBuddy 实际支持的自动化入口。记录实测版本和限制，不作未验证承诺。
