# Webhook Worker 伪流程

```text
on_webhook(request):
  verify_timestamp_and_hmac(request)
  if event_id_already_seen:
      return 200
  persist_event_id_and_payload()
  enqueue_local_wakeup()
  return 202

poller_loop():
  every interval_with_jitter:
    inbox = list_inbox()
    for candidate in inbox:
      try claim_task(candidate)
      if claim succeeds:
        run_agent_with_lease()
```

Webhook 与 Polling 可能同时发现同一任务；数据库原子 Claim 是最终仲裁。
