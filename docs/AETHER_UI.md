# Aether Owner Console

## Interface

- The default screen is the private mobile-first chat.
- The Evolution Readiness page reports evidence-backed GROUND / TRACE launch gates; it activates nothing.
- The Control Center is a read-only monitoring surface for Reverse, Genesis and the independent Research Lab.
- Structured reports stay compact; detailed events link to their source GitHub Actions run where available.

## Control Center data flow

The dashboard at \`aether-ui/diagnostics.html\` reads \`GET /api/diagnostics\` and requests a refresh through \`POST /api/diagnostics/refresh\`. Both endpoints require the owner GitHub OAuth session and same-origin mutation protection. The Worker dispatches a single read-only workflow when the current snapshot is stale; a KV cooldown and workflow-run check prevent repeated dispatches.

The workflow reads Reverse's \`aether/state/test_evolution_trial.json\` and \`aether/config/settings.yaml\`, Genesis's append-only population history in public \`Aether_Lab/data/evolution/genesis/generations.jsonl\`, and Lab's \`status.json\` and \`evidence.jsonl\` through a sparse checkout of private \`Aether-data/lab/lab-ledger\`. It also reads recent GitHub Actions runs for Reverse, Genesis and Lab.

The collector publishes only a bounded summary through the webhook-authenticated Worker endpoint. The browser never receives private ledger files, candidate source, access tokens or webhook secrets. Lab's raw evidence remains private. The Worker encrypts the derived snapshot in KV as a short-lived runtime cache; source-of-truth data stays in GitHub.

The dashboard polls the API every 15 seconds. The collector is requested only when the snapshot is older than 60 seconds, so updates are near-real-time without an idle polling workflow. The dashboard cannot start experiments, change agent configuration, promote candidates or alter any safety gate.

## Preferred transport: authenticated private chat

The PWA entry point redirects to the Cloudflare Worker-hosted PWA. The Worker serves static assets and \`/config.js\` publicly before applying session checks; only \`/api/*\` routes require the owner session. The chat is same-origin, authenticates the repository owner through GitHub OAuth, and stores AES-GCM encrypted messages in a private Cloudflare KV namespace. The OAuth token is held only inside an encrypted HttpOnly session cookie. The browser never receives a GitHub token, Gemini key, webhook secret or encryption key.

Messages are encrypted with AES-GCM before being passed as GitHub Actions workflow inputs. The Actions runner decrypts them only for Aether reasoning and posts the response to the Worker using a separate webhook secret. The Worker API is owner-only and rate-limited.

## Legacy transport

There is no public-Issue fallback. If the Worker API is unavailable or misconfigured, the composer remains disabled and displays a connection error. Never route private chat messages through GitHub Issues.

## Deployment

See [the authenticated API deployment guide](../aether-api/README.md). The Pages workflow deploys \`aether-ui/\` from \`main\`; the Worker serves the same assets at the authenticated origin.
