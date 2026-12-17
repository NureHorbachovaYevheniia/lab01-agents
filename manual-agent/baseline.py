import os
from agent.reasoning import get_client


def one_shot_answer(goal):
    client = get_client()
    return client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        contents=goal + "\nВідповідай українською мовою.",
    ).text
