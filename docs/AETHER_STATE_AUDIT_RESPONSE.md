# Ответ на аудит состояния Aether / Reverse от 2026-12-09

Источник: пользовательский файл AETHER_STATE_ASSESSMENT.md, read-only аудит состояния main версии 3.1.11.

Это журнал исправлений, а не заявление о завершённой приёмке. Все PR, кроме явно помеченных merged, требуют проверки exact SHA.

| № | Замечание аудита | Исправление | Состояние |
|---|---|---|---|
| 1 | Тесты могут писать в рабочие SQLite/graph/workspace/drives файлы | PR #49: pytest autouse fixture перенаправляет DB, graph, workspace и homeostasis; env-переменные распространяются на subprocess; CI сравнивает SHA-256 деревьев aether/memory и aether/state до/после pytest и проверяет git diff | Реализация в PR; exact-SHA CI pending |
| 2 | Индексатор не видит тестовые импорты dist и реальные MCP-инструменты | PR #50: dist/*.js → src/*.ts mapping; scan src/mcp-tools-*.ts; число инструментов сверяется с docs/MCP.md; last_verified/updated_at берутся из неизменяемого created_at E1 evidence; indexer@3 | Реализация в PR; exact-SHA CI pending |
| 3 | Push-запуски и повторяющиеся telemetry/reflection записи раздувают ledger | PR #51 merged (7c91fb4): push-путь aether_sleep не запускает запись; telemetry reports отделены в schema v8; старые записи мигрируются; одинаковые durable reflections дедуплицируются; ночная компактизация измерений с сохранением evidence-linked строк и потолком 8 MiB. PR #54 отдельно делает aether_measure push read-only | Sleep/DB часть merged и Aether CI green; measurement push guard pending PR #54 |
| 4 | T0 решения не записаны; trace_origin/provenance рассогласованы | PR #52: создан AETHER_TRACE_DECISIONS.md; provenance — концептуальное поле, SQLite использует trace_origin, JSON/API — origin; зафиксированы пять prior families, PSI limits, DI/EIG proxy и safety rules | Документация в PR; exact-SHA checks pending. Lineage inheritance остаётся отдельным follow-up |
| 5 | README/EXECUTION_STATE и исследовательские заметки создают дрейф требований | PR #52: README ссылается на ROADMAP как единственный статус; docs/EXECUTION_STATE.md заменён compatibility stub; AGENTS.md направляет к ROADMAP; исторические consciousness/audit notes перемещены в docs/research и помечены ненормативными; aether/aether_test.md удалён | Документация в PR; Structure/Capabilities pending |
| 6 | Six-hour digest использует токен основного репозитория для private reverse-evolution-test | PR #52: отдельный secret REVERSE_EVOLUTION_TEST_READ_TOKEN; если он не задан, приватный репозиторий пропускается без публикации ложного 404; 403/404 не раскрываются как основной сбой | Код в PR; владельцу нужно настроить secret, если приватный раздел требуется |
| 7 | Календарные окна тормозят разработку и эксперименты | PR #53: cycle-based T1 gate требует 7 уникальных завершённых run ID, 0 PV violations и совпадения nominal/GROUND. Разработка и CI не ждут ночей; календарный soak остаётся отдельным доказательством временного дрейфа и финальной runtime-безопасности | Код в PR; Actions/report integration pending |

## Границы выводов

- В PR #51 push-triggered aether_sleep уже подтверждён как read-only по шагам workflow: все stateful шаги пропускаются при event=push.
- На момент аудита aether_measure всё ещё мог писать на push; это исправляется отдельным PR #54. До его merge не считать весь push-путь полностью read-only.
- Private reverse-evolution-test secret нельзя создать из этого изменения без действующего read-only credential владельца. Пока secret отсутствует, дайджест безопасно пропускает приватный раздел.
- Текущий граф/леджер не объявляются исправленными до запуска реального индексатора и ночной compaction после merge PR #49/#50/#54.
- Никакое из этих изменений не включает live evolution. evolution_enabled остаётся false; G5/G6/G7 и TRACE остаются shadow/проверяемыми этапами до своих gates.

## Ссылки на изменения

- [PR #49 — test-state isolation](https://github.com/ecooorg/reverse/pull/49)
- [PR #50 — indexer completeness](https://github.com/ecooorg/reverse/pull/50)
- [PR #51 — ledger and telemetry](https://github.com/ecooorg/reverse/pull/51)
- [PR #52 — documentation and digest](https://github.com/ecooorg/reverse/pull/52)
- [PR #53 — cycle-based TRACE gate](https://github.com/ecooorg/reverse/pull/53)
- [PR #54 — measurement push read-only](https://github.com/ecooorg/reverse/pull/54)