# Aether authenticated chat API

This Worker replaces the public GitHub-Issue message handoff with a same-origin, owner-authenticated chat. It serves the PWA assets and API from one `workers.dev` origin, so the encrypted HttpOnly session cookie is first-party on mobile browsers.

## Data flow

1. The owner signs in through a GitHub App. Only GitHub login `ecooorg` is accepted.
2. The Worker encrypts the OAuth access token into an eight-hour HttpOnly, Secure, SameSite=Lax cookie.
3. A chat message is stored in Cloudflare KV. The Worker encrypts the message with AES-256-GCM before passing it as a `workflow_dispatch` input.
4. The GitHub Actions runner decrypts the payload in memory/on its ephemeral filesystem, invokes Aether, and posts only the response to the Worker using a separate webhook secret.
5. The Worker stores the response in KV; the PWA polls the authenticated endpoint every five seconds.

The message text is not placed in plaintext in the GitHub Actions dispatch payload or the public Issue channel. The reply and user message are stored in the private KV namespace. Gemini receives the reasoning prompt. If web search is explicitly requested, the query is sent to Jina Search.

## One-time setup

The repository connection cannot create Cloudflare resources, GitHub Apps or repository secrets. Add these before deploying:

### GitHub repository Variables

- `GITHUB_APP_CLIENT_ID` — GitHub App client ID (may be added after the first Worker deploy).
- Existing Aether variables: `AETHER_GEMINI_DIRECT_MODE=true`, `ENABLE_WEB_SEARCH=true`, `JINA_READER_BASE_URL=https://r.jina.ai`, `MODEL_CASCADE_LIGHT=gemini-3.5-flash-lite,gemini-3.1-flash-lite`, `MODEL_CASCADE_STRONG=gemini-3.5-flash-lite,gemini-3.1-flash-lite`.

The deploy workflow creates `AETHER_CHAT_KV_ID`, then sets `AETHER_API_URL` and `AETHER_CHAT_URL` from the Worker deployment URL.

### GitHub repository Secrets

- `CLOUDFLARE_API_TOKEN` — Cloudflare API token with Workers Scripts:Edit and Workers KV Storage:Edit.
- `CLOUDFLARE_ACCOUNT_ID`.
- `GITHUB_APP_CLIENT_SECRET`.
- `SESSION_ENCRYPTION_KEY` — generate a high-entropy value, e.g. `openssl rand -base64 32`. Use the exact same value for the GitHub Actions secret and Worker secret.
- `AETHER_API_WEBHOOK_SECRET` — generate a separate high-entropy value, e.g. `openssl rand -hex 32`. It authenticates runner-to-Worker result delivery.

### GitHub App

After the first Worker deployment, copy its `workers.dev` URL and create a GitHub App with callback URL:

`https://<your-worker-host>/auth/callback`

Configure the GitHub App with repository permission **Actions: Read and write**, enable user authorization, and install it only on `ecooorg/reverse`. Add its Client ID as the `GITHUB_APP_CLIENT_ID` repository Variable and Client Secret as `GITHUB_APP_CLIENT_SECRET` repository Secret. The Worker uses PKCE (`S256`) and includes repository ID `1405636802` in the token exchange, restricting the user access token to this repository. Only the `ecooorg` login is accepted.

Add its Client ID as the `GITHUB_APP_CLIENT_ID` repository Variable and Client Secret as `GITHUB_APP_CLIENT_SECRET` repository Secret. The Worker uses a GitHub App user access token with the repository-specific `Actions: write` permission. Install the app only on `ecooorg/reverse`, enable user authorization, and set the callback URL above. The authorization flow uses PKCE (`S256`) and the token exchange includes repository ID `1405636802` to restrict the token to this repository. No broad OAuth scope is requested. The Worker rejects every login except `ecooorg`.

## Deploy

Run **Actions → Deploy Aether authenticated chat API → Run workflow**. The workflow creates/reuses the KV namespace, deploys the Worker and assets, sets its server-side secrets, records the Worker URL as repository Variables and requests a Pages redeployment.

If the first deployment ran before the GitHub App was configured, add the GitHub App Client ID/Secret and rerun the deployment workflow. Open the GitHub Pages URL; it redirects to the same-origin Worker-hosted chat.

## Operational security

- Never place GitHub App, Gemini, webhook or encryption secrets in PWA files, Git commits or repository Variables.
- The API is owner-only and rate-limited to ten messages per minute.
- The Worker keeps at most the latest 100 messages in the UI and applies a 30-day KV TTL.
- The GitHub workflow accepts private chat dispatch only from the repository owner.
- The old public Issue #27 remains available for legacy operations but is no longer the private-chat transport.
- Revoke the GitHub App authorization from GitHub settings if the session/device is lost. Access tokens expire after eight hours; sign in again after expiry.
