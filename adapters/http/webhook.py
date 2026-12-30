from __future__ import annotations

import hashlib
import hmac
import time


def verify_gateway_webhook(
    secret: str,
    timestamp: str,
    raw_body: bytes,
    signature_header: str,
    *,
    tolerance_seconds: int = 300,
) -> bool:
    try:
        event_time = int(timestamp)
    except (TypeError, ValueError):
        return False
    if abs(int(time.time()) - event_time) > tolerance_seconds:
        return False
    expected = hmac.new(
        secret.encode("utf-8"),
        timestamp.encode("ascii") + b"." + raw_body,
        hashlib.sha256,
    ).hexdigest()
    if not signature_header.startswith("v1="):
        return False
    supplied = signature_header[3:]
    return hmac.compare_digest(expected, supplied)
