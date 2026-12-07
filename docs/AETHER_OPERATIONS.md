# Aether operations

## Required repository configuration

Add repository secret `GEMINI_API_KEY` to enable Gemini-backed responses to free-text owner messages. Status and slash-command paths do not require a model key; without the secret, Aether stores the message and posts an explicit unavailable response. Calls and tokens are bounded per pulse and recorded in SQLite. The nightly sleep workflow also uses the secret for optional reflection/consolidation; if the key is absent, it completes deterministic consolidation without a model call.

GitHub Actions must have read/write access to repository contents and issues for state commits and issue comments. The current workflows persist only Aether state and graph files; autonomous Reverse source evolution is disabled.

## Run locally

```bash
python3.12 -m venv .venv
. .venv/bin/activate
pip install -r aether/requirements.txt
python -m aether.main --mode status
python -m aether.main --mode pulse --dry-run --stimulus /status
pytest -q tests/aether tests/reverse
```

Set `AETHER_DB_PATH` to place SQLite state outside the checkout. Do not commit API keys, private binaries or user data.
