"""Delegation log (ADR-0002 Phase 3, law L10): one line per ERLA sub-agent start and stop, and one per answer the
chat answer gate checked (scripts/answergate.py hands it the gate's record; production-readiness 2026-11-30, m11).

Run by the plugin's SubagentStart / SubagentStop hooks (scripts/subagent_log.py hands the hook JSON on
stdin to ``python -m erla.hooklog`` in ERLA's runtime). It appends ``{"cmd": "hook.subagent", ...}`` to the
site's retrieval log, so evaluations and reviews see from code, not from the model's wording, which
ERLA agents ran and for how long. Only ``erla:*`` agents are logged; other plugins' agents are not
ERLA's business. Logging never blocks or fails an agent: every error ends quietly with exit 0.
"""

from __future__ import annotations

import json
import sys
from typing import Any


ANSWERGATE_NAMES = ("event", "agent_type", "session_id", "outcome", "error_type")       # short strings
ANSWERGATE_COUNTS = ("packet", "reported", "unverified", "claims_unbacked", "inconsistent")   # ints and a bool
ANSWERGATE_OUTCOMES = ("passed", "sent_back", "warned", "error")


def _answergate(payload: dict[str, Any]) -> dict[str, Any] | None:
    """A chat answer gate record (erla.answergate.record; production-readiness 2026-11-30, m11). Only its known
    fields, with their types (short names, integer counts), are kept, so no answer text or value can reach the
    log through this path."""
    if payload.get("outcome") not in ANSWERGATE_OUTCOMES:
        return None
    out: dict[str, Any] = {"cmd": "hook.answergate"}
    out.update({k: v for k in ANSWERGATE_NAMES if isinstance(v := payload.get(k), str) and len(v) <= 80})
    out.update({k: v for k in ANSWERGATE_COUNTS if isinstance(v := payload.get(k), int)})
    return out


def record(payload: dict[str, Any]) -> dict[str, Any] | None:
    """The log line for one hook event, or None when it is not an ERLA agent's start or stop or an answer gate
    record."""
    if payload.get("cmd") == "hook.answergate":
        return _answergate(payload)
    event = str(payload.get("hook_event_name") or "")
    agent = str(payload.get("agent_type") or "")
    if event not in ("SubagentStart", "SubagentStop") or not agent.startswith("erla:"):
        return None
    out: dict[str, Any] = {"cmd": "hook.subagent", "event": event, "agent_type": agent,
                           "agent_id": str(payload.get("agent_id") or ""), "session_id": str(payload.get("session_id") or "")}
    if event == "SubagentStop":
        out["last_message_chars"] = len(str(payload.get("last_assistant_message") or ""))
    return out


def main() -> int:
    try:
        rec = record(json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}"))
        if rec is not None:
            from .config import load_config
            from .report import append_log
            append_log(load_config(validate=False), rec)
    except Exception:              # noqa: BLE001 - a log line is never worth blocking an agent
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
