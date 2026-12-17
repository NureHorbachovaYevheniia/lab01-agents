from fastapi.testclient import TestClient

from app.agent import root_agent
from app.environment import lookup_architecture_style
from app.fast_api_app import app


def test_agent_wiring():
    assert root_agent.name == "root_agent"
    assert lookup_architecture_style in root_agent.tools


def test_local_api_lists_agent():
    # No model call: verifies the FastAPI/ADK route and app discovery.
    with TestClient(app) as client:
        response = client.get("/list-apps")
        assert response.status_code == 200
        assert "app" in response.json()
