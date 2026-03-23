"""Resource-aware model failover helpers for benchmark runs."""

from __future__ import annotations

import asyncio
from collections.abc import Iterable
import os
import shutil

_LIMIT_ERROR_MARKERS = (
    "429",
    "too many requests",
    "resource_exhausted",
    "rate limit",
    "overloaded",
    "quota exceeded",
)

_DEFAULT_RALPH_MODEL_CHAIN = [
    "gemini-3.1-pro-preview",
    "gemini-3.1-flash-preview",
    "gemini-2.5-flash",
]


def is_limit_error(exc: Exception) -> bool:
    """Returns True when an exception looks like a model-limit failure."""
    message = str(exc).lower()
    return any(marker in message for marker in _LIMIT_ERROR_MARKERS)


def build_failover_chain(
    primary_model: str, fallback_model: str | None
) -> list[str]:
    """Builds an ordered list of models to try."""
    chain: list[str] = [primary_model]
    if fallback_model and fallback_model != primary_model:
        chain.append(fallback_model)
    return chain


def format_chain(chain: Iterable[str]) -> str:
    """Formats model chain for logs."""
    return " -> ".join(chain)


def get_ralph_model_chain() -> list[str]:
    """Gets Ralph model chain from env or sensible defaults."""
    env_value = os.getenv("RALPH_MODEL_CHAIN", "").strip()
    if env_value:
        chain = [part.strip() for part in env_value.split(",") if part.strip()]
        if chain:
            return chain
    return list(_DEFAULT_RALPH_MODEL_CHAIN)


def pick_next_model(current_model: str, candidates: Iterable[str]) -> str | None:
    """Picks the first candidate model that is different from current."""
    for candidate in candidates:
        if candidate != current_model:
            return candidate
    return None


async def call_ralph_for_failure(
    *,
    prompt: str,
    model_name: str,
    timeout_seconds: int = 600,
) -> dict[str, str]:
    """Calls Ralph CLI to generate a workaround for a failed run."""
    if not shutil.which("ralph"):
        return {
            "status": "skipped",
            "reason": "ralph binary not found in PATH",
            "stdout": "",
            "stderr": "",
        }

    process = await asyncio.create_subprocess_exec(
        "ralph",
        "--model",
        model_name,
        prompt,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        stdout, stderr = await asyncio.wait_for(
            process.communicate(), timeout=timeout_seconds
        )
        return {
            "status": "ok" if process.returncode == 0 else "failed",
            "return_code": str(process.returncode),
            "stdout": stdout.decode("utf-8", errors="replace"),
            "stderr": stderr.decode("utf-8", errors="replace"),
        }
    except TimeoutError:
        process.kill()
        await process.wait()
        return {
            "status": "timeout",
            "reason": f"ralph timed out after {timeout_seconds}s",
            "stdout": "",
            "stderr": "",
        }
