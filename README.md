# Reverse and Aether

This repository contains two cooperating systems.

**Reverse** is a compact, local-first analysis core for software investigation and optimization experiments. It ships a CLI and a standalone Model Context Protocol (MCP) stdio server, and focuses on deterministic observations, repeatable interleaved benchmarks, behavior checks and typed, hash-chained research evidence. It does not embed an AI planner and does not reimplement specialist reverse-engineering tools.

**Aether** is an optional Python 3.12 cognitive subsystem that works with Reverse. It keeps persistent memory and a truth-valued knowledge graph, talks to its owner through a private chat and GitHub Issues, consolidates memory nightly, and contains a guarded pipeline for autonomous source evolution that is **currently disabled**.

> **State as of version 2.0.82.** Reverse product patches A–P are done and Q is partial; the residuals are listed in [CAPABILITIES.md](docs/CAPABILITIES.md). Aether is deployed (private chat verified end to end, Gemini model cascade verified by a live smoke run, Docker validation sandbox, remote CI gates and a remote rollback workflow). Autonomous evolution stays off until a deliberate failure-and-rollback drill and a model-generated candidate trial pass. GROUND phase G0 is **done**; G1 is **in progress** (G1-01 through G1-06 delivered and verified; G1-07 deterministic corpus implementation is in progress); G2–G7 remain not started. TRACE is specified but not implemented; see [Roadmap and stages](#roadmap-and-stages). Read CAPABILITIES.md before relying on any result.

## Contents

- [Requirements](#requirements) · [Install from source](#install-from-source) · [Quick start](#quick-start)
- [MCP connection](#mcp-connection)
- [Design principles](#design-principles)
- [Aether](#aether) · [Owner Console](#owner-console)
- [Roadmap and stages](#roadmap-and-stages)
- [How changes are delivered](#how-changes-are-delivered) · [CI diagnostics](#ci-diagnostics)
- [Repository layout](#repository-layout) · [Documentation](#documentation) · [License](#license)

## Requirements

- Node.js 22 or newer and npm.
- Optional: `ps` on Unix-like systems for process inventory and sampling.
- For Aether: Python 3.12 and `pip install -r aether/requirements.txt` (`google-genai`, `pydantic`, `PyYAML`, `pytest`). Aether adds no npm runtime dependencies.

No Ghidra, Frida, Rizin, GDB, perf, eBPF, ETW, Instruments or native compiler is required for the built-in Reverse features. External engines are reported as available only when they are actually detected.

## Install from source

```bash
git clone https://github.com/ecooorg/reverse.git
cd reverse
npm ci
npm run build
npm test
npm link
reverse --help
```

Run without linking: `node dist/cli-main.js --help`. The repository's own verification runs in GitHub Actions; see [How changes are delivered](#how-changes-are-delivered).

## Quick start

```bash
# Inspect a native executable header (ELF, PE, Mach-O)
reverse binary ./path/to/program --json

# Inventory source files and textual imports
reverse source ./my-project --json

# Read direct npm dependencies
reverse dependencies ./my-project --json

# List visible processes, then sample one for 3 seconds
reverse processes --limit 100 --json
reverse profile 1234 --duration 3000 --interval 250 --json

# Benchmark a command (no shell; one --arg per argument)
reverse benchmark --command node --arg ./script.js --repeat 5 --timeout 30000 --json

# Check a command's exact output against an expected-values JSON file
reverse validate --command node --arg ./script.js --expected ./expected.json

# Check local runtime and storage readiness, list analyzers
reverse doctor
reverse analyzers

# Start the MCP server
reverse mcp
```

Other command groups: `compare`, `hotspots`, `fixtures`, `workspace`, `decide`, `javascript`, `dotnet`, `wasm`, `android`, `setup`, `mcp-http`, the legacy analyzers `analyze-legacy-windows`, `analyze-legacy-linux`, `analyze-legacy-mac`, and `query-knowledge` (Patch Q, partial). Run `reverse --help` for the full list.

Output is always JSON (`--json` is accepted and has no effect). Reverse stores evidence and benchmark artifacts under `~/.reverse`; set `REVERSE_HOME` to choose another directory and `REVERSE_EXEC_TIMEOUT_MS` to change the timeout of helper executables (`ps`, `tasklist`, `powershell`).

## MCP connection

Reverse implements the MCP JSON-RPC stdio transport. The exact tool list is generated into [MCP.md](docs/MCP.md) and checked against `tools/list` by CI (currently **78 tools**): process inspection, interleaved benchmark suites, stored baselines, typed evidence, hash-chained research sessions with hypothesis promotion and artifact linking, static analysis and provider tools, the controlled optimization loop, runtime analyzers, and the legacy Windows, Linux, Mac and Android analyzers plus the partial unified compatibility tools. MCP prompts and resources are served too, and an optional token-gated HTTP transport exists (see MCP.md).

Command-running tools are refused unless the server starts with `REVERSE_MODE=CONTROLLED_EXECUTION` and a `REVERSE_COMMAND_ALLOWLIST`. Process inventory supports offset pagination; tool results are capped at 1 MiB.

```json
{
  "mcpServers": {
    "reverse": {
      "command": "node",
      "args": ["/absolute/path/to/reverse/dist/mcp-server.js"]
    }
  }
}
```

The server writes protocol messages to stdout. Do not add logging to stdout; diagnostics belong on stderr.

## Design principles

1. The model proposes hypotheses; Reverse reports observations and measurements.
2. Findings carry status, timestamp, host, coverage, limitations and evidence references.
3. External analysis engines are providers, never silently simulated.
4. Commands execute locally. Reverse does not upload inspected binaries and makes no network calls from its core.
5. Reverse never modifies the original target. Changes apply only to isolated workspace copies, under `CONTROLLED_EXECUTION` with an explicit `confirm: true`. Benchmark and validation commands execute user-supplied commands with the current user's permissions; over MCP they are off unless the mode and allowlist are set.
6. A timing improvement is not proof of semantic equivalence.
7. Analogies and AI guesses are hypotheses, kept apart from facts and promoted only by same-session validation or benchmark evidence.
8. The legacy track is for open-source software or software whose developers and rights holders consent; see [SECURITY.md](docs/SECURITY.md).
9. Uncertainty is reported, not hidden: a result the traces do not determine is reported as undetermined or partial.

## Aether

Aether is a Python subsystem isolated from the Reverse runtime; it reaches Reverse only through a narrow CLI bridge.

| Part | What it does | Where |
|---|---|---|
| Cognitive loop | Pulse every 30 minutes and on owner messages; codelets compete for a small global workspace | `aether/core/` |
| Memory | Letta-style CoreMemory (persona, owner context, focus) with guarded edits, plus a SQLite archive of episodes and reflections | `aether/core/memory.py`, `aether/memory/` |
| Knowledge graph | Hypergraph with strength and confidence per edge, activation spreading, conflict protection for confident facts | `aether/core/hypergraph.py` |
| Homeostasis | Four drives (curiosity, coherence, efficiency, Reverse mastery) | `aether/core/homeostasis.py` |
| Sleep | Nightly consolidation, source indexing and optional model reflection | `aether/core/sleep_engine.py` |
| Model access | Gemini cascades with per-pulse call and token limits; explicit, owner-requested web research through a reader service | `aether/llm/`, `aether/skills/` |
| Reverse bridge | Allowlisted Reverse commands only (`doctor`, `analyzers`, `--help` today) | `aether/bridge/` |
| Evolution pipeline | Hypothesis → Critic → isolated worktree → disposable Docker sandbox (no network, no secrets) → fast-forward push → explicit remote gates → automatic revert on failure. **Disabled** | `aether/core/evolution.py`, `scripts/`, `.github/workflows/aether_*.yml` |

**Talking to Aether.** Use the private chat in the Owner Console (GitHub OAuth, encrypted messages) or comment on the Aether Issue conversation. Commands: `/status`, `/sleep`, `/graph [query]`, `/experiment [goal]`; any other text goes through the cognitive pulse and is answered with Gemini when `GEMINI_API_KEY` is configured. Only the repository owner can trigger processing. Issues in a public repository are public; use the private chat for anything sensitive. Details: [Chat guide](docs/AETHER_CHAT_GUIDE.md).

**Run locally.**

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install -r aether/requirements.txt
python -m aether.main --mode status
python -m aether.main --mode pulse --dry-run --stimulus /status
pytest -q tests/aether tests/reverse
```

**Evolution safety posture.** Evolution is limited to a narrow allowlist of analysis, benchmark and provider source files, one changed file per candidate, a protected ring that Aether can never modify (its own core, storage, configuration, workflows and tests), a Critic score threshold, an isolated sandbox and remote gates that must pass for the exact candidate commit. It remains off until a failing-check rollback drill and a model-generated candidate trial succeed. See [Evolution protocol](docs/AETHER_EVOLUTION.md) and [Operations](docs/AETHER_OPERATIONS.md) (required secrets, variables and permissions).

**What Aether does not yet do.** In the committed state its knowledge graph is empty, its drives follow fixed rules rather than measurements, and its bridge to Reverse is limited to health checks. Closing that gap is the purpose of the GROUND stage below.

## Owner Console

A static, installable PWA deployed through GitHub Pages and a Cloudflare Worker. It shows the conversation and recent Actions runs. The Worker authenticates the owner through GitHub OAuth, stores AES-GCM encrypted messages in a private KV namespace, and forwards them to Aether through Actions; no token or model key is exposed to the page. See [Owner Console guide](docs/AETHER_UI.md) and [Worker deployment](aether-api/README.md).

## Roadmap and stages

Status always lives in [docs/ROADMAP.md](docs/ROADMAP.md) (*Status at a glance*); this section only orients you.

| Track | Scope | Status |
|---|---|---|
| Reverse patches A–L | 1.0 foundation | done |
| Reverse patches M, N, O, P | Legacy Windows, Linux, Classic Mac / early macOS, Android | done |
| Reverse patch Q | Unified compatibility report, newer-generation inventory, knowledge query | partial; residuals in CAPABILITIES.md |
| Aether integration (2.0.x) | Memory, graph, chat, evolution safeguards | delivered; evolution disabled |
| **GROUND** (G0–G7) | Real measurements through Reverse, observation ledger, graph built from verifiable evidence, real drives and a Critic that reads data | G0 **done**; G1 **in progress**; G2–G7 **not started**. See [spec](docs/AETHER_GROUNDING_SPEC.md) and [roadmap](docs/AETHER_GROUNDING_ROADMAP.md) |
| **TRACE** (T0–T8) | Calibrated retrodiction of Aether's own history, evolution safety envelope, controlled launch of autonomous evolution, staged widening, optional legacy-analysis posteriors | **planned**, specified in [spec](docs/AETHER_TRACE_SPEC.md) and [roadmap](docs/AETHER_TRACE_ROADMAP.md); concept in [TRACE.md](docs/TRACE.md) |

Done: **P** (closed at 1.5.22). Partial: **Patch Q** (unified compatibility report and newer-generation inventory; residuals remain in CAPABILITIES.md). GROUND G0 is done; G1 is in progress; G2–G7 and TRACE remain planned until their documented acceptance gates pass.\n\nThe headline goal of TRACE is measurable: when Aether explains where a state or a regression of its own came from, its stated probabilities match observed frequencies on seeded histories, and it says "undetermined" when the traces do not decide. The stage documents define the scorecard.

## How changes are delivered

AI assistants change the repository directly on `main` through the connected GitHub integration: small atomic commits, fast-forward updates guarded by the expected SHA, no branches, pull requests or ZIP archives, and no manual copying by the owner. There is therefore no pre-merge review; safety comes from tests, structure checks, disabled-by-default or shadow-mode features, backward-compatible migrations and fast fix-forward or revert after a red run. The owner works from GitHub's website and has no local terminal, so every check that matters is encoded in tests and workflows. The full rules for assistants are in [AGENTS.md](AGENTS.md).

Verification workflows: **Capabilities** (build, tests and the capability suite; one Linux job per push, full Linux/macOS/Windows matrix by hand), **Structure**, **Supply chain**, **Aether CI** (Python tests, Docker sandbox build and smoke test) and the manual **Nightly Full Verification** and **Mutation testing**.

## CI diagnostics

All established workflows publish a ZIP artifact with detailed logs and a separate `AI-DEBUG-SUMMARY.md`, including on failed runs. The summary prioritizes concrete compiler, runtime and assertion evidence, lists test names, command lines, file and line references, stack context, capability failures and JUnit failures, and redacts recognized secret-like values. Give it to an AI assistant to diagnose most failures without the full archive. See [GITHUB.md](docs/GITHUB.md) for artifact contents and limitations.

## Repository layout

```
src/                Reverse TypeScript product
tests/              Reverse tests, capability suite and quality gates
tests/aether/       Aether Python tests          tests/reverse/   Bridge tests
aether/             Aether subsystem: core, llm, storage, comms, bridge, skills, config, state, memory
aether-api/         Cloudflare Worker (authenticated chat API)
aether-ui/          Owner Console PWA
scripts/            Operational scripts (evolution rollback)
docs/               Documentation
.github/workflows/  CI, Aether runtime and deployment workflows
```

Nested directories are permitted by policy; GROUND G0-10 and the nested-tooling acceptance are done. Follow the current tooling and path constraints in AGENTS.md before adding nested product files.

## Documentation

| Topic | Document |
|---|---|
| Rules for AI assistants | [AGENTS.md](AGENTS.md) |
| Roadmap and current status | [docs/ROADMAP.md](docs/ROADMAP.md) |
| Architecture (implemented vs planned) | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) |
| Capabilities and limitations | [docs/CAPABILITIES.md](docs/CAPABILITIES.md) |
| Security model | [docs/SECURITY.md](docs/SECURITY.md) |
| MCP tool contract | [docs/MCP.md](docs/MCP.md) |
| Benchmark methodology | [docs/BENCHMARKS.md](docs/BENCHMARKS.md) |
| CI, workflows and diagnostics | [docs/GITHUB.md](docs/GITHUB.md) |
| Audit log (newest first) | [docs/AUDIT.md](docs/AUDIT.md) |
| Aether architecture, evolution, operations, chat, console | [docs/AETHER_ARCHITECTURE.md](docs/AETHER_ARCHITECTURE.md), [docs/AETHER_EVOLUTION.md](docs/AETHER_EVOLUTION.md), [docs/AETHER_OPERATIONS.md](docs/AETHER_OPERATIONS.md), [docs/AETHER_CHAT_GUIDE.md](docs/AETHER_CHAT_GUIDE.md), [docs/AETHER_UI.md](docs/AETHER_UI.md) |
| TRACE concept | [docs/TRACE.md](docs/TRACE.md) |
| GROUND stage (Russian) | [Specification](docs/AETHER_GROUNDING_SPEC.md), [Roadmap](docs/AETHER_GROUNDING_ROADMAP.md) |
| TRACE stage (Russian) | [Specification](docs/AETHER_TRACE_SPEC.md), [Roadmap](docs/AETHER_TRACE_ROADMAP.md) |

New contributors and assistants: read [AGENTS.md](AGENTS.md), then *Status at a glance* in the roadmap.

## License

MIT (see `package.json`).
