# Changelog entries 4.50 to 4.51 (moved from CHANGELOG.md, text unchanged)

## 4.51 — One task ledger

- Owner question 2026-12-12: lists of done and planned tasks drift apart between documents. Protocol (`docs/INDEX.md` rule 2): `NEXT.md` is the only ledger (table row or `- Done:` line); other documents cite ids without a status. New test `test_task_ids_have_one_ledger_in_next_md` checks that ids cited in ROADMAP, EXECUTION_STATE and AETHER_EVOLUTION exist in NEXT.md and that ids listed as delivered in EXECUTION_STATE are done there.
- Found by the test: EXECUTION_STATE listed EV-11 as delivered while NEXT.md has it in progress; the line now names the scorer and says the task stays open. ROADMAP has no rows for several ids (EV-10, WF-03, WF-04) that NEXT.md holds; that is allowed, the reverse is not.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.

## 4.50 — Audit fixes: chat context size, stale versions in documents

- BUG-01 (owner audit, confirmed): `aether-api/worker.js` sent the last ten messages, and ten replies of 12000 characters exceed GitHub's 65535-character `workflow_dispatch` payload once sealed (UTF-8, AES-GCM, Base64), so the message would be marked failed. `fitContext` now drops the oldest messages (and cuts a single oversized one) until the estimated sealed size is at most 60000 characters. Tests: new `test_conversation_context_is_fitted_to_the_github_dispatch_limit` runs the function in Node; the expectation in `test_private_messages_are_encrypted_before_workflow_dispatch` changed from the literal `list.slice(-10)` call to `fitContext(text,list)` because the code changed.
- DOC-01/02 (confirmed): NEXT.md named 4.6 as current and `docs/ARCHITECTURE.md` named 3.1.71; both now point to `package.json`, ROADMAP and NEXT.md instead of repeating a number. DOC-03: `docs/INDEX.md` lists five status words; new test `test_documents_do_not_state_a_stale_product_version_as_current` checks NEXT.md, ARCHITECTURE.md, README.md and ROADMAP.md against `package.json`. Not done: a line-by-line status review of CAPABILITIES.md and AETHER_ARCHITECTURE.md.
- Not changed: gates, thresholds, allowlist, protected paths, sandbox limits, remote checks, rollback, `evolution_enabled=false`, the 147 ceiling.
