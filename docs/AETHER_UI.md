# Aether Owner Console (PWA)

## What it is

A responsive static web app published through GitHub Pages. It can be installed as a PWA on supported desktop and mobile browsers. No rented server, external frontend framework or browser-side API key is required.

## Features

- Aether Direct Channel discovery and conversation history.
- Message composition with shortcuts for `/status`, `/graph`, `/experiment` and `/sleep`.
- Clipboard handoff to the authenticated GitHub Issue comment page. The owner pastes and explicitly submits each message.
- Recent GitHub Actions run status.
- Responsive layout, install prompt, static-shell service worker and offline app shell.

## First-time setup

1. The Aether Owner Console Pages workflow deploys `aether-ui/` on changes to `main`.
2. GitHub Pages must be enabled for the repository with Build and deployment → Source: GitHub Actions. If deployment is rejected because Pages is disabled, enable it in Settings → Pages.
3. Open https://ecooorg.github.io/reverse/ after deployment succeeds.
4. If the channel does not exist, select Create channel in GitHub. Confirm the Issue title is Aether Direct Channel and create it while signed in as the repository owner.
5. Return to the PWA; it polls the public GitHub API and displays the channel. Messages are copied and submitted in GitHub's Issue page.

## Security and limitations

- The page never receives GEMINI_API_KEY_8, GEMINI_API_KEY_9 or a GitHub token.
- It does not write to GitHub REST API. The owner submits messages in GitHub's own authenticated UI. This avoids a private write credential in static browser code.
- GitHub Issues and comments in a public repository are publicly readable. Do not post secrets, credentials, personal data or confidential content.
- Unauthenticated GitHub REST API rate limits apply. The app refreshes every ~90 seconds and never caches issue content in the service worker.
- The app shell opens offline, but conversation and workflow status require internet. Chat is asynchronous, not real-time streaming.


## Mobile chat usability (2.0.25)

- The composer stays sticky at the bottom of the mobile viewport, with safe-area padding and a compact history area.
- Machine-readable JSON bot reports are collapsed under an optional technical-details disclosure; ordinary owner/Aether messages remain readable in the conversation.
- Draft text remains in the composer after opening GitHub. The current static-PWA security model still requires pasting into GitHub and pressing Comment; it does not silently post comments.
