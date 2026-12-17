# ADK Architecture Assistant

Use `bash setup-mac.sh` from the parent folder first. Then from this folder:

```bash
uv run adk telemetry disable
uv run adk web . --host 127.0.0.1 --port 8080
```

Open http://127.0.0.1:8080/dev-ui/?app=app . In another terminal:

```bash
agents-cli run "Що таке гексагональна архітектура?"
agents-cli lint
uv run pytest tests/unit tests/integration
```

No cloud telemetry or cloud credentials are required for this local prototype. The tests do not call Gemini. Live CLI and Playground are separate checks.
