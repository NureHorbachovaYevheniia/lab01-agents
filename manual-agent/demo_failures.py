"""Контрольовані відмови з підмінною функцією рішень, без API."""
from agent.loop import run_agent


def repeated_lookup(*args):
    return {"action": "lookup_architecture_style", "arguments": {"name": "layered"}, "decision_summary": "Test: unreachable goal"}


def invalid(*args):
    return {"action": "unknown_action", "arguments": {}, "decision_summary": "Test: invalid action"}


for label, fn in [("MAX_STEPS", repeated_lookup), ("Unknown action", invalid)]:
    state = run_agent(label, decision_fn=fn)
    print(label, "=>", state.stop_reason, state.observations[0])
