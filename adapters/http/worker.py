from __future__ import annotations

import asyncio
import logging
import random
from collections.abc import Awaitable, Callable
from typing import Any

from adapters.http.client import GatewayClient

logger = logging.getLogger("agent_gateway.adapter.worker")
TaskHandler = Callable[[dict], Awaitable[dict | str | None]]


async def run_polling_worker(
    client: GatewayClient,
    handler: TaskHandler,
    *,
    poll_seconds: float = 30.0,
    lease_renew_seconds: float = 30.0,
) -> None:
    """Poll, atomically claim, renew and report tasks. The handler executes the actual work."""
    backoff = poll_seconds
    while True:
        try:
            await client.heartbeat()
            claimed = await client.claim()
            if claimed is None:
                await asyncio.sleep(poll_seconds + random.uniform(0, min(5.0, poll_seconds / 4)))
                backoff = poll_seconds
                continue
            await _execute_claim(client, claimed, handler, lease_renew_seconds)
            backoff = poll_seconds
        except asyncio.CancelledError:
            raise
        except Exception:
            logger.exception("Gateway polling iteration failed")
            await asyncio.sleep(min(backoff, 300.0) + random.uniform(0, 5.0))
            backoff = min(backoff * 2, 300.0)


async def _execute_claim(
    client: GatewayClient,
    claim: dict,
    handler: TaskHandler,
    renew_seconds: float,
) -> None:
    task = claim["task"]
    task_id = task["task_id"]
    attempt_id = claim["attempt_id"]
    lease_token = claim["lease_token"]
    timeout = max(1, int(task.get("timeout", 3600)))
    await client.start(task_id, lease_token)

    stop_renewal = asyncio.Event()
    lease_lost = asyncio.Event()

    async def renew_loop() -> None:
        while not stop_renewal.is_set():
            try:
                await asyncio.wait_for(stop_renewal.wait(), timeout=renew_seconds)
                return
            except asyncio.TimeoutError:
                pass
            try:
                await client.renew(task_id, lease_token)
            except Exception:
                logger.exception("Lease renewal failed for task %s", task_id)
                lease_lost.set()
                return

    async def heartbeat_loop() -> None:
        while not stop_renewal.is_set():
            try:
                await asyncio.wait_for(stop_renewal.wait(), timeout=30.0)
                return
            except asyncio.TimeoutError:
                try:
                    await client.heartbeat()
                except Exception:
                    logger.exception("Agent heartbeat failed during task %s", task_id)

    renew_task = asyncio.create_task(renew_loop())
    heartbeat_task = asyncio.create_task(heartbeat_loop())
    lease_lost_task = asyncio.create_task(lease_lost.wait())
    execution = asyncio.create_task(handler(task))
    try:
        done, _ = await asyncio.wait(
            {execution, lease_lost_task},
            timeout=timeout,
            return_when=asyncio.FIRST_COMPLETED,
        )
        if lease_lost.is_set():
            execution.cancel()
            return
        if execution not in done:
            execution.cancel()
            report = {
                "status": "failed",
                "error": {"code": "EXECUTION_TIMEOUT", "message": "Agent handler exceeded task timeout"},
            }
        else:
            try:
                value = execution.result()
                if isinstance(value, dict) and value.get("status") in {"done", "failed", "needs_input"}:
                    report = value
                else:
                    report = {"status": "done", "result": value}
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                report = {
                    "status": "failed",
                    "error": {"code": "AGENT_EXECUTION_ERROR", "message": str(exc)[:1000]},
                }
        if not lease_lost.is_set():
            await client.submit_result(
                task_id,
                attempt_id,
                lease_token,
                report["status"],
                result=report.get("result"),
                error=report.get("error"),
                input_request=report.get("input_request"),
                artifacts=report.get("artifacts"),
            )
    finally:
        stop_renewal.set()
        renew_task.cancel()
        heartbeat_task.cancel()
        lease_lost_task.cancel()
        await asyncio.gather(renew_task, heartbeat_task, lease_lost_task, return_exceptions=True)
        if not execution.done():
            execution.cancel()
            await asyncio.gather(execution, return_exceptions=True)
