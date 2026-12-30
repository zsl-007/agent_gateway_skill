# Cloud Code 接入说明

“Cloud Code”可能指不同厂商/宿主产品，当前仓库不将它等同于 Claude Code，也不假定其支持 MCP、后台常驻进程或本地命令。

接入前请先确定产品厂商、完整产品名称、版本和部署形态。之后按以下顺序验证：

1. 是否支持 MCP Streamable HTTP 客户端。
2. 是否支持自定义 Authorization Header 或 Secret 注入。
3. 是否能常驻运行 Worker。
4. 是否开放可被 Worker handler 调用的自动化执行入口。

如果 MCP 不可用，使用通用 HTTP Polling Worker Adapter；handler 只能调用经验证的 Cloud Code 自动化接口。记录实测版本与限制后再将配置加入正式接入文档。
