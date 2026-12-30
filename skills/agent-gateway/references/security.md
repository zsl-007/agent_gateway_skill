# 安全检查

- Key、Webhook secret、Lease token 不进入 Git、日志或提示词输出。
- 使用 HTTPS；验证 Gateway 主机名和证书。
- Webhook 验证签名、时间戳、event_id。
- 对通知去重；对任务创建使用幂等键。
- 不接受未经授权的跨用户任务。
- 附件只通过 Gateway 受控下载接口读取。
- 对指令和附件内容保持 Agent 自身安全策略；Gateway 的授权不代表内容可信。
