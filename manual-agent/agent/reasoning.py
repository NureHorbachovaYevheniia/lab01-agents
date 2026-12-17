import json
import os
from .errors import DecisionError

AGENT_INSTRUCTION = """
You are a decision component for an educational architecture agent.
Return exactly one JSON object with action, arguments, decision_summary.
Available actions:
- lookup_architecture_style, arguments: {"name": "style-id"}.
  Known IDs: layered, client-server, microservices, event-driven,
  pipes-and-filters, hexagonal. Use an English ID for any unknown style too.
- finish, arguments: {"answer": "final answer in Ukrainian"}.
Rules:
1. For each specific style, call lookup separately before answering.
2. Use only verified observations for facts about specific styles.
3. If NOT_FOUND, acknowledge missing information; do not invent facts.
4. If ERROR, correct the previous decision.
5. Never repeat an already completed lookup.
6. General questions about software architecture may be answered directly.
7. decision_summary must be one short sentence, not detailed reasoning.
"""
_client = None


def get_client():
    global _client
    if _client is None:
        from dotenv import load_dotenv
        from google import genai
        from google.genai import types
        load_dotenv()
        _client = genai.Client(http_options=types.HttpOptions(
            timeout=20000,
            retry_options=types.HttpRetryOptions(attempts=2, initial_delay=1, max_delay=2),
        ))
    return _client


def build_observation(goal, observations, step, max_steps):
    known = "\n".join(f"- {item}" for item in observations) or "None yet."
    return (f"GOAL: {goal}\nCURRENT STEP: {step} of {max_steps}\n"
            f"VERIFIED OBSERVATIONS:\n{known}\n"
            "AVAILABLE ACTIONS: lookup_architecture_style, finish")


def parse_decision(text):
    try:
        decision = json.loads(text)
    except (TypeError, json.JSONDecodeError) as exc:
        raise DecisionError("invalid JSON from model") from exc
    if not isinstance(decision, dict):
        raise DecisionError("decision must be a JSON object")
    return decision


def get_decision(goal, observations, step, max_steps):
    from google.genai import types
    client = get_client()
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        contents=build_observation(goal, observations, step, max_steps),
        config=types.GenerateContentConfig(system_instruction=AGENT_INSTRUCTION,
                                           response_mime_type="application/json",
                                           thinking_config=types.ThinkingConfig(thinking_level="MINIMAL")),
    )
    return parse_decision(response.text)
