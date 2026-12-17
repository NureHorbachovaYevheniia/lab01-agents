import pytest
from agent.environment import lookup_architecture_style
from agent.errors import DecisionError
from agent.validator import validate_decision
from agent.loop import run_agent


def test_lookup():
    assert lookup_architecture_style(" EVENT_DRIVEN ").startswith("event-driven:")


def test_missing():
    assert lookup_architecture_style("blackboard").startswith("NOT_FOUND")


def test_validator():
    with pytest.raises(DecisionError):
        validate_decision({"action": "delete", "arguments": {}, "decision_summary": "test"})


def test_finish():
    state = run_agent("test", lambda *a: {"action": "finish", "arguments": {"answer": "ok"}, "decision_summary": "done"}, trace_dir=None)
    assert state.stop_reason == "finish"
    assert state.final_answer == "ok"


def test_limit():
    state = run_agent("test", lambda *a: {"action": "lookup_architecture_style", "arguments": {"name": "layered"}, "decision_summary": "test"}, max_steps=4, trace_dir=None)
    assert state.stop_reason == "MAX_STEPS"
    assert state.llm_calls == 4


def test_invalid_action_observation():
    state = run_agent("test", lambda *a: {"action": "delete", "arguments": {}, "decision_summary": "test"}, max_steps=4, trace_dir=None)
    assert state.observations[0].startswith("ERROR:")
