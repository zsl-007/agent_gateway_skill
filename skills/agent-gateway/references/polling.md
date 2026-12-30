# Polling

Polling 是可靠兜底，不是可选的临时方案。默认间隔建议 30 秒并加入 jitter；429/5xx 使用指数退避；认证失败应停止并提示 Key 过期/撤销。先 list_inbox，再 claim_task；也可使用服务端支持的有限等待查询。领取成功与否以 claim_task 响应为准。
