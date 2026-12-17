#!/usr/bin/env bash
# Run via bash setup-mac.sh from the extracted project (macOS).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd -P)"
command -v uv >/dev/null || { echo 'uv is required.'; exit 1; }
command -v agents-cli >/dev/null || echo 'Note: agents-cli is needed for the optional CLI/lint checks.'
umask 077
# The existing environments on the user's Mac can be reused. Never delete them.
BASE="$HOME/.local/share/uv-venvs"
mkdir -p "$BASE"
for NAME in manual-agent adk-agent; do
  DIR="$ROOT/$NAME"
  TARGET="$BASE/$NAME"
  if [ -e "$DIR/.venv" ] || [ -L "$DIR/.venv" ]; then
    if [ ! -L "$DIR/.venv" ] || [ "$(readlink "$DIR/.venv")" != "$TARGET" ]; then
      echo "Existing unexpected .venv: $DIR/.venv; leaving it untouched."
      exit 1
    fi
  fi
  if [ ! -x "$TARGET/bin/python" ]; then
    if [ -e "$TARGET" ]; then
      echo "Existing environment is incomplete: $TARGET; leaving it untouched."
      exit 1
    fi
    uv venv --python 3.12 "$TARGET"
  fi
  if [ ! -L "$DIR/.venv" ]; then
    ln -s "$TARGET" "$DIR/.venv"
  fi
  echo "Local environment: $TARGET"
  if [ "$NAME" = adk-agent ]; then
    (cd "$DIR"; UV_PROJECT_ENVIRONMENT="$TARGET" uv sync --inexact --dev --extra lint)
  else
    (cd "$DIR"; UV_PROJECT_ENVIRONMENT="$TARGET" uv sync --inexact --dev)
  fi
done
# API key is requested once; terminal echo disabled. Never overwrite an existing .env.
if [ ! -f "$ROOT/manual-agent/.env" ] && [ ! -f "$ROOT/adk-agent/.env" ]; then
  printf 'Paste your Gemini API key (hidden): '
  IFS= read -rs KEY
  printf '\n'
  if [ -z "$KEY" ]; then echo 'Empty key; setup stopped.'; exit 1; fi
  printf 'GEMINI_API_KEY=%s\nGEMINI_MODEL=gemini-3.5-flash-lite\nGOOGLE_GENAI_USE_VERTEXAI=FALSE\nGOOGLE_GENAI_USE_ENTERPRISE=FALSE\n' "$KEY" > "$ROOT/manual-agent/.env"
  unset KEY
fi
if [ ! -f "$ROOT/manual-agent/.env" ]; then cp "$ROOT/adk-agent/.env" "$ROOT/manual-agent/.env"; fi
if [ ! -f "$ROOT/adk-agent/.env" ]; then cp "$ROOT/manual-agent/.env" "$ROOT/adk-agent/.env"; fi
chmod 600 "$ROOT/manual-agent/.env" "$ROOT/adk-agent/.env"
(cd "$ROOT/adk-agent"; uv run --no-sync adk telemetry disable)
echo 'Setup completed. No iCloud settings changed.'
