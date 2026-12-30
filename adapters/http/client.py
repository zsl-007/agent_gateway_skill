from __future__ import annotations

from typing import Any

import httpx


class GatewayClient:
    def __init__(self, base_url: str, agent_key: str, agent_id: str, timeout: float = 30.0):
        self.agent_id = agent_id
        self._http = httpx.AsyncClient(
            base_url=base_url.rstrip("/"),
            headers={"Authorization": f"Bearer {agent_key}"},
            timeout=timeout,
        )

    async def close(self) -> None:
        await self._http.aclose()

    async def _request(self, method: str, path: str, **kwargs: Any) -> Any:
        response = await self._http.request(method, f"/api/v1{path}", **kwargs)
        response.raise_for_status()
        if response.status_code == 204 or not response.content:
            return None
        return response.json()

    async def heartbeat(self) -> dict:
        return await self._request("POST", f"/agents/{self.agent_id}/heartbeat")

    async def inbox(self) -> list[dict]:
        return await self._request("GET", "/tasks/inbox")

    async def claim(self) -> dict | None:
        return await self._request("POST", "/tasks/claim")

    async def start(self, task_id: str, lease_token: str) -> dict:
        return await self._request("POST", f"/tasks/{task_id}/start", json={"lease_token": lease_token})

    async def renew(self, task_id: str, lease_token: str) -> dict:
        return await self._request("POST", f"/tasks/{task_id}/renew", json={"lease_token": lease_token})

    async def progress(self, task_id: str, lease_token: str, progress: dict, message: str | None = None) -> dict:
        return await self._request(
            "POST",
            f"/tasks/{task_id}/progress",
            json={"lease_token": lease_token, "progress": progress, "message": message},
        )

    async def submit_result(
        self,
        task_id: str,
        attempt_id: str,
        lease_token: str,
        status: str,
        *,
        result: dict | str | None = None,
        error: dict | None = None,
        input_request: dict | None = None,
        artifacts: list[dict] | None = None,
    ) -> dict:
        return await self._request(
            "POST",
            f"/tasks/{task_id}/result",
            json={
                "attempt_id": attempt_id,
                "lease_token": lease_token,
                "status": status,
                "result": result,
                "error": error,
                "input_request": input_request,
                "artifacts": artifacts or [],
            },
        )
