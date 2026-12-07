# Aether GitHub Issues guide

Create an Issue or comment on the dedicated Aether conversation. Only the repository owner may trigger processing; Actions bot comments are ignored.

Commands:

- `/status` — CoreMemory, graph counts, archival recall and API budget.
- `/sleep` — memory consolidation and Reverse source indexing.
- `/experiment [goal]` — reports the evolution gate; source mutation remains disabled by default.
- `/graph [query]` — activate matching graph nodes and related facts.
- Any other text — owner message routed through the cognitive pulse and answered with Gemini when GEMINI_API_KEY is configured. The prompt includes up to ten recent Issue comments, CoreMemory and the top workspace signals; without the secret, the message is stored and Aether reports that model reasoning is unavailable.

The response is posted to the same Issue. The GitHub Actions workflow uses the repository's `GITHUB_TOKEN`; no external server is required.
