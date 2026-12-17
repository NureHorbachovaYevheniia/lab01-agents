from .errors import DecisionError

ALLOWED_ACTIONS = {"lookup_architecture_style": {"name"}, "finish": {"answer"}}


def validate_decision(decision: dict) -> None:
    if not isinstance(decision, dict):
        raise DecisionError("decision must be a JSON object")
    action = decision.get("action")
    if not isinstance(action, str) or action not in ALLOWED_ACTIONS:
        raise DecisionError(f"unknown action: {action!r}")
    args = decision.get("arguments")
    if not isinstance(args, dict) or set(args) != ALLOWED_ACTIONS[action]:
        raise DecisionError("incorrect arguments")
    for value in args.values():
        if not isinstance(value, str) or not value.strip():
            raise DecisionError("arguments must be non-empty strings")
    summary = decision.get("decision_summary")
    if not isinstance(summary, str) or not summary.strip():
        raise DecisionError("missing decision_summary")
