import json
from dataclasses import asdict
from pathlib import Path
from time import perf_counter
from uuid import uuid4
from .environment import lookup_architecture_style
from .errors import DecisionError
from .reasoning import get_decision
from .state import AgentState
from .validator import validate_decision

MAX_STEPS = 6


def execute_action(decision, state):
    action = decision["action"]
    args = decision["arguments"]
    if action == "lookup_architecture_style":
        return lookup_architecture_style(args["name"])
    if action == "finish":
        state.final_answer = args["answer"]
        state.finished = True
        state.stop_reason = "finish"
        return "FINISHED"
    raise DecisionError("unknown action")


def run_agent(goal, decision_fn=get_decision, max_steps=MAX_STEPS, trace_dir="traces"):
    state = AgentState(goal=goal)
    started = perf_counter()
    print(f"\nМета агента: {goal}", flush=True)
    for step in range(1, max_steps + 1):
        state.step = step
        tick = perf_counter()
        decision = None
        print(f"\n--- Крок {step}/{max_steps} ---", flush=True)
        try:
            state.llm_calls += 1
            print("Очікуємо відповідь Gemini..." if decision_fn is get_decision else "Підмінна функція рішень (без API)...", flush=True)
            decision = decision_fn(goal, state.observations.copy(), step, max_steps)
            print("Рішення:\n" + json.dumps(decision, ensure_ascii=False, indent=2), flush=True)
            validate_decision(decision)
            observation = execute_action(decision, state)
        except DecisionError as exc:
            observation = f"ERROR: {exc}"
        print(f"Результат дії: {observation}", flush=True)
        print(f"Час виконання кроку: {perf_counter() - tick:.3f} с", flush=True)
        state.observations.append(observation)
        state.trace.append({"step": step, "decision": decision, "observation": observation,
                            "elapsed_seconds": round(perf_counter() - tick, 3)})
        if state.finished:
            print("Агент завершив роботу.", flush=True)
            break
    if not state.finished:
        state.finished = True
        state.stop_reason = "MAX_STEPS"
        print("Досягнуто MAX_STEPS.", flush=True)
        state.final_answer = "Не вдалося досягти мети за встановлену кількість кроків."
    if trace_dir is not None:
        directory = Path(trace_dir)
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{uuid4().hex}.json"
        data = asdict(state) | {"elapsed_seconds": round(perf_counter() - started, 3)}
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Trace: {path}")
    return state
