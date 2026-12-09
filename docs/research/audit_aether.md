> **Ненормативный исследовательский материал.** Этот файл сохранён для исторического контекста. Он не является спецификацией, требованием, решением владельца или источником статуса. Нормативные контракты находятся в `docs/AETHER_MOTIVATION.md`, `docs/AETHER_TRACE_SPEC.md` и `docs/ROADMAP.md`.

# Aether audit — актуальное состояние на 2026-12-08

## Итог

- Production version **2.0.97**; GROUND G1 milestone **2.1.0** complete; G2 is in progress; G2-01 schema contracts are accepted on exact SHA `b05af8d8a954c626eb9905cee63b78e87697edb2` (Aether CI 48034577954, Capabilities 48034577921, Structure 48034577946, Supply chain 48034577890). G2-01 and G2-02 are done. G2-02 exact SHA `61a2de5fc85f21da8daa1ecc4a2ec4043a3fb086`: Aether CI 48036479335, Capabilities 48036479324, Structure 48036479082, Supply chain 48036479305 all passed. G2-03…G2-09 and G3–G7 remain open.
- TRACE T0–T8 не начаты, кроме T2-07, который по явному разрешению владельца перенесён в G1-12 и выполнен досрочно.
- `grounding.enabled: true` действует только в `mode: shadow`; `evolution_enabled: false`. Ни одного live evolution candidate не создавали.
- Все первоначальные findings аудита исправлены и проверены тестами, exact-SHA CI, post-persistence ledger и изолированным реальным rollback-дриллом.

## Findings и disposition

### 1. Паритет отката — исправлено и проверено

`aether/config/settings.yaml` — единственный источник `security.allowed_evolution_paths` и `max_changed_files`. Critic и `scripts/aether-evolution-path-policy.sh` используют одинаковую сегментную семантику `**`; отдельный Bash allowlist удалён. Regression corpus покрывает разрешённые, вложенные и запрещённые пути. Реальный workflow-run rollback в `ecooorg/reverse-evolution-test` завершился success: candidate `64cc1ade59a49625dc5cd57e2e07580e48e5cbc9`, rollback run `48019109786`, revert commit `4ddffbfdcd02a15bb35c47ab84893c7c51d5c8c8`. Проверено отсутствие candidate-файла на remote main.

### 2. Runner identity — исправлено и подтверждено данными

`_host()` читает `RUNNER_OS`, `RUNNER_ARCH`, `ImageOS` и `ImageVersion`; override сохранён, локальный fallback — `local`. Observation contract не расширялся. Реальный ledger содержит `gh-linux-x64-ubuntu26-20261129.15.1`.

### 3. Ночной сон и потеря состояния — исправлено и проверено

Измерения независимы; persistence и отчёт стоят до финального acceptance gate. После persistence выполняется read-only `--mode ledger`, который проверяет три completed observations текущего SHA, ожидаемые профили/цели и runner class. Sleep dispatch `48019937221` прошёл на SHA `09e255fae8a04c086ae043522eba4dc962d81ab4`; Aether CI `48019704508`, Capabilities `48019704437`, Structure `48019704400`, Supply chain `48019704471` — success. IDs: `obs_742dd051eaa942e29fb2807073a4d75a`, `obs_dbcc9e5d4f6d4546aa37eebd40cefd97`, `obs_bbbe26d8a08d45b79dd4332356edee62`.

**Расписание 03:00 UTC:** workflow active, cron `0 3 * * *` присутствует, но Actions history не содержит `schedule` event; видны явные `workflow_dispatch` runs. Причина не установлена. Exact-SHA dispatch-and-wait acceptance path работает.

### 4. Предварительное разрешение live evolution — устранено

`EXECUTION_STATE.md` больше не заявляет о заранее выданном разрешении. D-6 требует свежую явную инструкцию владельца на финальном gate после ELG-1…ELG-9 и обязательных дрилов. Production `evolution_enabled` остаётся false.

### 5. Документальный дрейф — устранён

README указывает на ROADMAP; AGENTS §5 согласован с nested tooling; D-07 отражает shadow default; Architecture, Capabilities, GROUND/TRACE roadmaps, audit и execution checkpoint синхронизированы. Версия 2.1.0 закрывает G1-12.

## Решения владельца, подтверждённые 2026-12-08

- D-1: `Ring-Change = warn`.
- D-4: T7 отложить.
- D-5: предварительный потолок — 2 candidate-verification runs/week; Actions-minutes budget установить после измерения в T0. До этого live evolution запрещена.
- D-6: нет предварительного разрешения на live evolution; требуется свежая явная инструкция после всех launch gates.

## Следующие этапы

1. G2-03 structural indexer: deterministic recursive TS import/export and MCP/CLI registration graph.
2. G3–G7 по зависимостям; G4 калибрует шум каждой метрики на повторных сериях, G7 требует KPI и минимум 14 ночей.
3. TRACE T0 после G6 (параллельно G7); T4-01…03 можно выполнить раньше, если их зависимости остаются выполненными.
4. T3 shadow — 14 суток; T8 soak — 28 суток. Календарные ворота нельзя заменить кодом или единичным CI.

## Не утверждается

- GROUND/TRACE полностью завершены.
- Production autonomous evolution включена или разрешена.
- Причина отсутствия scheduled run в 03:00 UTC установлена.
