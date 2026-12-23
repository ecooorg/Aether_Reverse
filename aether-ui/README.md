# Aether Owner Console

The mobile-first PWA is served from the authenticated Cloudflare Worker origin. It contains the private Aether chat, the evidence-backed Evolution Readiness view, and the read-only Aether Control Center.

## Control Center

Open \`./diagnostics.html\` after signing in with the owner GitHub account. The dashboard shows Reverse trial-state metrics, Genesis population/generation metrics, private Lab evidence aggregates, recent GitHub Actions runs, consistency warnings, a combined experiment timeline, and the canonical read-only Execution Register (81 cross-project task rows).

The browser calls only owner-authenticated Worker endpoints. A read-only GitHub Actions collector is dispatched on demand when the cached snapshot is older than 60 seconds. It reads Reverse state, public Genesis population history, and the private Aether-data Lab ledger; it publishes a compact derived snapshot to the Worker. Private ledger rows and credentials are never sent to the browser. The collector does not start experiments, modify agent state, or promote candidates.

The UI polls every 15 seconds; the collector is rate-limited to one run per minute. The Cloudflare KV value is an encrypted runtime cache, not the source of truth. Source evidence remains in the owning GitHub repositories.

## Chat

The composer uses the authenticated private Worker chat and never falls back to public GitHub Issues. The service worker caches only static application assets; API responses are not cached.
