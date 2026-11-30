#!/usr/bin/env python3
"""ERLA G3 answer gate launcher (standard library only).

Run by the plugin's Stop hook and its SubagentStop hook for the ERLA agent (hooks/hooks.json) when a turn ends,
through uv like the MCP server (``uv run --no-project --python >=3.11 answergate.py``). It loads
``erla/answergate.py`` from the plugin's server copy by path (no runtime started) and prints its decision: block
the stop once when the answer reports values no verify_packet of the session passed, or warn the user when they are
still unverified on the continuation.

A gate that could not run is not a pass (L10), but a Stop hook that blocks on its own failure would send the agent
back with nothing it can fix: an error here ends the turn with a warning to the user that the answer was not
checked. ``onFailure`` does not apply to Stop hooks.

Each answer it checks is logged (outcome and counts, no text) through ``erla.hooklog`` in ERLA's runtime, as
subagent_log.py logs agent starts and stops, so the health report can count answers sent back, answers that
reached the user unverified, and answers the gate could not check (production-readiness 2026-11-30, m11).
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import launch  # noqa: E402  (same folder: the plugin's server copy)

GATE = launch.SERVER_SRC / "erla" / "answergate.py"
LOG_TIMEOUT_S = 10       # as subagent_log.py; the hook's own timeout is 30 s (hooks/hooks.json)


def log(rec: dict) -> None:
    """Hand one record to erla.hooklog in ERLA's runtime; a log line never changes or delays the decision beyond
    its timeout, and any failure is dropped (the decision has already been made)."""
    try:
        if launch.install_running() or not launch.installed_ok():
            return
        env = dict(os.environ)
        env.pop("PYTHONPATH", None)
        subprocess.run([str(launch.VPY), "-P", "-m", "erla.hooklog"], input=json.dumps(rec).encode("utf-8"),
                       capture_output=True, timeout=LOG_TIMEOUT_S, env=env, cwd=str(launch.DATA))
    except Exception:              # noqa: BLE001 - logging must never change the gate's decision
        pass


def main() -> int:
    inp: object = {}
    rec = None
    try:
        inp = json.loads(sys.stdin.buffer.read().decode("utf-8", "replace") or "{}")
        spec = importlib.util.spec_from_file_location("erla_answergate_hook", GATE)
        if spec is None or spec.loader is None:
            raise ImportError(f"cannot load {GATE.name}")
        mod = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = mod
        spec.loader.exec_module(mod)
        out, rec = mod.check(inp if isinstance(inp, dict) else {})
    except Exception as exc:                         # never silent: the user sees the answer went unchecked
        out = {"systemMessage": f"ERLA answer gate (G3) could not check this answer ({type(exc).__name__}): treat "
                                "its values as NOT VERIFIED unless the packet shows a passing verify_packet."}
        ev = inp if isinstance(inp, dict) else {}
        rec = {"cmd": "hook.answergate", "event": str(ev.get("hook_event_name") or ""),
               "agent_type": str(ev.get("agent_type") or ""), "session_id": str(ev.get("session_id") or ""),
               "outcome": "error", "error_type": type(exc).__name__}
    if out:
        sys.stdout.write(json.dumps(out))
        sys.stdout.flush()
    if rec:
        log(rec)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
