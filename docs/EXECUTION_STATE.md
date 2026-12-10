# Execution state

**Status:** IN_PROGRESS  
**Objective:** Complete Reverse Package 4 — bounded compatibility and input-safety engineering.  
**Authoritative queue:** `NEXT.md`, Package 4.  
**Governing rules:** `AGENTS.md` sections 2, 4, 6, 10, 13 and 14.  
**Base main SHA inspected:** `5843b02d903f40a9b77d05d3dcafe8dad71b84f7`.  
**Product version target:** `3.1.58`.

## Completed implementation work

- P4-01: untrusted MCP resource and prompt-data JSON wrapping; bounded strings, keys, depth, collection width and response bytes; regression fixtures for target strings, resources, manifests, package metadata and installer-script evidence.
- P4-02: deterministic fast-check coverage for O/P/Q parser and metadata paths; bounded Info.plist, newer-generation header/name and Linux package metadata readers.
- P4-03: newer-generation authorization/source-SHA provenance; capture scenario/record digests and replay validation; authorization checks on comparisons; unified compatibility claim evidence/confidence validation.
- P4-04: machine-readable provider, host-platform, target-family and hardening support/limitation inventory.
- P4-05: compatibility record schema validation for source, license metadata, calendar retrieval date, scope, confidence, staleness and contradiction references.

## Verification and remaining work

- All changed TypeScript files still require the repository's exact TypeScript 5.9 printer, build, unit tests, capability suite, format/size/lint/structure checks and push-triggered Actions on the final SHA.
- The full Capabilities matrix (`os: all`: Linux, macOS, Windows; Node 22 and 24) is a mandatory manual workflow_dispatch gate. The connected GitHub tools are read-only for workflow dispatch; they cannot start this matrix. Do not report it as passed or close Package 4 until the owner starts it in GitHub Actions and its run passes.
- No new platform support, external provider, licensed corpus, runtime oracle or legal claim is authorized. The operator authorization remains self-declared; capture digests are not signatures.

## Next action

Finish the package's atomic mainline commit with all version carriers and docs, inspect exact-SHA push workflows and logs, fix any failures, then request the owner-triggered full Capabilities `os: all` run. Keep Package 4 pending verification until that final manual gate passes.
