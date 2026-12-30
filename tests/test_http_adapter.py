import asyncio

from adapters.http.webhook import verify_gateway_webhook
from adapters.http.worker import _execute_claim


class FakeGatewayClient:
    def __init__(self):
        self.calls = []

    async def start(self, task_id, lease_token):
        self.calls.append(("start", task_id, lease_token))
        return {}

    async def renew(self, task_id, lease_token):
        self.calls.append(("renew", task_id, lease_token))
        return {}

    async def heartbeat(self):
        self.calls.append(("heartbeat",))
        return {}

    async def submit_result(self, task_id, attempt_id, lease_token, status, **kwargs):
        self.calls.append(("result", task_id, attempt_id, lease_token, status, kwargs))
        return {}


def test_webhook_signature_and_timestamp_validation():
    import hashlib
    import hmac
    import time

    secret = "whsec-test"
    timestamp = str(int(time.time()))
    body = b'{"event_id":"evt-1"}'
    signature = hmac.new(secret.encode(), timestamp.encode() + b"." + body, hashlib.sha256).hexdigest()
    assert verify_gateway_webhook(secret, timestamp, body, f"v1={signature}")
    assert not verify_gateway_webhook(secret, timestamp, body + b"!", f"v1={signature}")


def test_worker_starts_executes_and_submits_done_result():
    client = FakeGatewayClient()

    async def handler(task):
        return {"summary": "complete"}

    claim = {
        "task": {"task_id": "task-1", "timeout": 10},
        "attempt_id": "attempt-1",
        "lease_token": "lease-secret",
    }
    asyncio.run(_execute_claim(client, claim, handler, renew_seconds=0.05))
    assert client.calls[0] == ("start", "task-1", "lease-secret")
    result_call = [call for call in client.calls if call[0] == "result"][0]
    assert result_call[1:5] == ("task-1", "attempt-1", "lease-secret", "done")
    assert result_call[5]["result"] == {"summary": "complete"}


def test_worker_can_report_needs_input():
    client = FakeGatewayClient()

    async def handler(task):
        return {
            "status": "needs_input",
            "input_request": {"question": "Choose a destination", "required": ["destination"]},
        }

    claim = {
        "task": {"task_id": "task-2", "timeout": 10},
        "attempt_id": "attempt-2",
        "lease_token": "lease-secret",
    }
    asyncio.run(_execute_claim(client, claim, handler, renew_seconds=0.05))
    result_call = [call for call in client.calls if call[0] == "result"][0]
    assert result_call[4] == "needs_input"
    assert result_call[5]["input_request"]["required"] == ["destination"]
