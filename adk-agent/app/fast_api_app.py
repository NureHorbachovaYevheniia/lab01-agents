import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from google.adk.cli.fast_api import get_fast_api_app

AGENT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(AGENT_DIR / ".env")
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "FALSE"

app: FastAPI = get_fast_api_app(
    agents_dir=str(AGENT_DIR),
    web=True,
    trace_to_cloud=False,
    otel_to_cloud=False,
)
app.title = "Architecture Assistant"
app.description = "AI agent for software architecture styles"

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8080)
