# Documentation map

Read [AGENTS.md](../AGENTS.md) first; it is the sole instruction and authority entry point. This index only maps active documentation. The synchronized self-improvement specification set is normative; historical plans and snapshots belong in private Aether-data.

## Rules

1. List every live `docs/*.md` file below and enforce its byte limit.
2. One topic, one authoritative document. Task status lives only in `NEXT.md`.
3. Git commit history and annotated tags are the authoritative change history. Prepare release notes only when the Owner explicitly requests them; never generate them automatically.
4. Move superseded documents to private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/`; never keep public historical copies.
5. Do not paste logs. Record exact run IDs and SHAs.
6. Keep links valid and documentation status aligned with NEXT.md and exact-SHA evidence.

## Status words

working · implemented, not accepted · planned · experimental · blocked. Task state is in NEXT.md; runtime status comes from code, configuration and exact-SHA workflow evidence.

## Map

| Topic | Documents |
|---|---|
| Rules and execution queue | [AGENTS.md](../AGENTS.md), [NEXT.md](../NEXT.md) |
| Change history | Git commits and annotated release tags; release notes only on explicit Owner request |
| Core architecture and MCP | [ARCHITECTURE.md](ARCHITECTURE.md), [CAPABILITIES.md](CAPABILITIES.md), [MCP.md](MCP.md) |
| Security and benchmarks | [AGENTS.md](../AGENTS.md), [BENCHMARKS.md](BENCHMARKS.md) |
| Delivery and verification | [GITHUB.md](GITHUB.md) |
| Python cognitive subsystem and UI | [AETHER_ARCHITECTURE.md](AETHER_ARCHITECTURE.md), [aether-api/README.md](../aether-api/README.md) |
| Self-improvement specifications | [SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md](SELF_IMPROVEMENT_SYSTEM_SPECIFICATION.md), [AI_MODEL_ORCHESTRATION.md](AI_MODEL_ORCHESTRATION.md), [AI_AGENT_ROLES_AND_RESPONSIBILITIES.md](AI_AGENT_ROLES_AND_RESPONSIBILITIES.md), [SELF_IMPROVEMENT_LIFECYCLE.md](SELF_IMPROVEMENT_LIFECYCLE.md), [CAPABILITY_EVALUATION.md](CAPABILITY_EVALUATION.md), [EVOLUTION_MEMORY_AND_KNOWLEDGE.md](EVOLUTION_MEMORY_AND_KNOWLEDGE.md), [DOCUMENTATION_COMPLIANCE.md](DOCUMENTATION_COMPLIANCE.md), [SELF_IMPROVEMENT_REQUIREMENTS.json](SELF_IMPROVEMENT_REQUIREMENTS.json) |
| Traceability and synchronization | [SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md](SELF_IMPROVEMENT_TRACEABILITY_MATRIX.md), [SELF_IMPROVEMENT_SYNC.md](SELF_IMPROVEMENT_SYNC.md), [SELF_IMPROVEMENT_SYNC.json](SELF_IMPROVEMENT_SYNC.json) |
| Historical archive | Private `ecooorg/Aether-data/archive/superseded-docs/Aether_Reverse/` and `archive/documentation-cleanup/` (non-authoritative) |

Last reviewed against the root `VERSION` file.

## The new half of the agent

- [Architecture of the united agent](https://github.com/ecooorg/Aether/blob/main/docs/UNITED_AGENT_ARCHITECTURE.md) — Explorer, Critic and homeostat in `champion/`, their memory and journal.
- [Development plan](https://github.com/ecooorg/Aether/blob/main/docs/DEVELOPMENT_PLAN.md) — what is under way. The champion is paused since 2026-12-28.

The technical documents above describe the frozen original (`aether/`, `src/`): code that stays and is tested, but not run.
