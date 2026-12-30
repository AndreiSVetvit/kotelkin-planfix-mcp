from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from planfix_mcp.client import PlanfixAPIError, PlanfixClient
from planfix_mcp.config import Settings, configure_logging


async def _run_preflight() -> int:
    try:
        settings = Settings.from_env()
    except ValueError as exc:
        print(f"[FAIL] Invalid environment configuration: {exc}")
        return 2

    if not settings.base_url.startswith(("http://", "https://")):
        print("[FAIL] PLANFIX_BASE_URL must start with http:// or https://")
        return 2

    configure_logging(settings.log_level)
    client = PlanfixClient(settings)

    try:
        print("[STEP] GET /ping")
        ping = await client.get("/ping")
        print(f"[OK] Ping response type: {type(ping).__name__}")

        print("[STEP] GET /workspace/list")
        workspaces = await client.get("/workspace/list")
        _print_workspace_summary(workspaces)

        if os.getenv("PLANFIX_PREFLIGHT_TASK_LIST", "0").strip() == "1":
            print("[STEP] POST /task/list (optional)")
            tasks = await client.list_tasks({})
            print(f"[OK] Task list endpoint responded, payload keys: {sorted(tasks.keys())}")
        else:
            print("[SKIP] Optional /task/list check is disabled (set PLANFIX_PREFLIGHT_TASK_LIST=1)")

        print("[PASS] Preflight completed")
        return 0
    except PlanfixAPIError as exc:
        print(f"[FAIL] {exc}")
        if exc.status_code is not None:
            print(f"[INFO] status={exc.status_code}")
        if exc.endpoint:
            print(f"[INFO] endpoint={exc.endpoint}")
        return 1
    finally:
        await client.aclose()


def _print_workspace_summary(payload: dict[str, Any]) -> None:
    items: list[Any] = []
    for key in ("workspaces", "workspace", "data", "result"):
        value = payload.get(key)
        if isinstance(value, list):
            items = value
            break
    print(f"[OK] Workspace endpoint responded, detected list size: {len(items)}")


def _check_offline() -> int:
    try:
        settings = Settings.from_env()
    except ValueError as exc:
        # Configuration errors can contain raw environment values or keyring details.
        name = next((key for key in (
            "PLANFIX_BASE_URL", "PLANFIX_TOKEN", "PLANFIX_TIMEOUT_SEC",
            "PLANFIX_RETRY_MAX", "PLANFIX_MIN_REQUEST_INTERVAL_SEC",
            "PLANFIX_STATUS_CHANGE_DELAY_SEC", "PLANFIX_SILENT_DEFAULT",
        ) if key in str(exc)), None)
        print(f"[FAIL] Check {name or 'configuration'} in the environment or OS keyring.")
        return 2

    url = settings.base_url
    try:
        parts = urlsplit(url)
        valid = (
            parts.scheme == "https" and parts.hostname and parts.username is None
            and parts.port != 0 and parts.path == "/rest"
            and not any(c.isspace() or c in "?#\\" for c in url)
        )
    except ValueError:
        valid = False
    if not valid:
        print("[FAIL] Expected PLANFIX_BASE_URL like https://your-company.planfix.ru/rest")
        return 2

    print("[PASS] REST URL format and local settings checked. Token present, access unverified.")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Check Planfix setup. Default mode contacts Planfix.")
    parser.add_argument("--offline", action="store_true", help="Check local settings without contacting Planfix")
    if parser.parse_args().offline:
        raise SystemExit(_check_offline())
    raise SystemExit(asyncio.run(_run_preflight()))


if __name__ == "__main__":
    main()
