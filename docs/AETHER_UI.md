# Aether Owner Console

## Interface
- Default screen: private mobile-first chat.
- Evolution Readiness reports evidence-backed GROUND / TRACE launch gates; it activates nothing.
- Control Center is read-only monitoring for Reverse, Genesis and the independent Research Lab.
- Compact reports link to their source GitHub Actions runs.

## Control Center data flow
The dashboard at `aether-ui/diagnostics.html` reads `GET /api/diagnostics` and refreshes through `POST /api/diagnostics/refresh`. Both require the owner GitHub OAuth session and same-origin mutation protection. The Worker dispatches one read-only workflow only when the snapshot is stale; KV cooldown and workflow-run checks prevent duplicate dispatches.

The workflow reads Reverse's `aether/state/test_evolution_trial.json` and `aether/config/settings.yaml`, Genesis's public Stage B population history, Lab's `status.json` and `evidence.jsonl` through a sparse checkout of private `Aether-data/lab/lab-ledger`, and recent Actions runs for all three repositories.

Only a bounded summary is sent to the webhook-authenticated Worker. The browser never receives private ledger files, candidate source, tokens or webhook secrets. Raw Lab evidence remains private. The Worker encrypts the derived snapshot in KV as a short-lived runtime cache; GitHub remains the source of truth.

The dashboard polls every 15 seconds; collection is requested only when the snapshot is older than 60 seconds. It cannot start experiments, change agent configuration, promote candidates or alter safety gates.

## Preferred transport: authenticated private chat
The PWA redirects to the Cloudflare Worker-hosted app. The Worker serves static assets and `/config.js` publicly; only `/api/*` requires the owner session. Chat is same-origin, authenticates through GitHub OAuth and stores AES-GCM encrypted messages in private Cloudflare KV. The OAuth token stays inside an encrypted HttpOnly session cookie; the browser never receives GitHub, Gemini, webhook or encryption keys.

Messages are encrypted before being passed as Actions workflow inputs. The runner decrypts them only for Aether reasoning and posts the response to the Worker using a separate webhook secret. The API is owner-only and rate-limited.

## Legacy transport
There is no public-Issue fallback. If the Worker API is unavailable or misconfigured, the composer stays disabled and shows a connection error; private chat messages are never routed through GitHub Issues.

## Deployment
See [the authenticated API deployment guide](../aether-api/README.md). Pages deploys `aether-ui/` from `main`; the Worker serves the same assets at the authenticated origin.
