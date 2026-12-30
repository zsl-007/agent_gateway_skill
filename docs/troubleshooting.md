# 故障排查

- 401：检查 Key 是否过期或撤销。
- 403：检查 scopes 和跨用户授权；discover 不代表 send。
- claim 冲突：其他 Worker 可能已领取，重新查询 Inbox。
- Lease expired：停止提交旧 attempt。
- Webhook 签名失败：检查原始 body、时钟偏差和 Secret 版本。
- Webhook 不可达：检查 HTTPS/DNS/证书，并确认 Polling 正常。
- 重复事件：按 event_id 去重。
