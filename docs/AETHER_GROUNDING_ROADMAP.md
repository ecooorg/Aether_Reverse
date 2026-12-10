# Aether Grounding — дорожная карта этапа GROUND (фазы G0–G7)

| Поле | Значение |
|---|---|
| Документ | `docs/AETHER_GROUNDING_ROADMAP.md` |
| Версия документа | 1.9 (G5-11 accepted; G5-12 goal registry and G6-09 structured Reflexion implemented; exact-SHA matrix and sleep acceptance recorded; см. §17) |
| Дата | 2026-12-10 |
| Парный документ | `docs/AETHER_GROUNDING_SPEC.md` (требования GR-xx, KPI K-x, инварианты I-x, риски RK-x) |
| Старт от | Reverse / Aether **2.0.45**, `evolution_enabled: false` |
| Результат | **2.3.0** — Aether с рабочим леджером измерений, графом на доказательствах, реальными кодлетами/драйвами и Critic v2 |
| Статус фаз | **G0: done**; **G1: done**; G2: **done** (G2-01…09 accepted; G2-06 exact-SHA CLI dispatch regression accepted in 3.1.20 (Aether CI 48361501860; Capabilities 48361501532; Structure 48361501626; Supply chain 48361501508)); G3: **in progress** (G3-01…04/G3-07 accepted; accelerated G3 7/7 independent real-graph evaluations passed with 0 invariant violations (latest accelerated run 48490179256); scenario-iteration acceptance remains 0/7; manual sleep telemetry is not a substitute for the 7 registered G3 scenario iterations); G4: **in progress** (G4-01/02/05/10 accepted; run 48489069225 calibrated M-01…M-08 and passed same-code controls, but later rerun 48490179256 failed with noisy M-04/M-05/M-06 and a failed same-code control; full acceptance still awaits stable calibration, scenario-iteration evidence and long-term baselines); G5: **in progress** (G5-01…05/G5-10/G5-11 accepted; G5-12 hierarchy and proposal-only tests; G5-06/07 shadow instrumentation, independent replay, scenario-iteration evaluator and owner-authorized activation/legacy-rollback workflow implemented; exact-SHA sleep acceptance 48490837769 finalized G5 evidence, but `owner_authorization_ref=null`, eight G5 scenario iterations including runtime-safety evidence remain open; mode stays shadow; Aether CI 48375770642 passed); G6: **in progress** (G6-01…04/G6-06/07/G6-09 implemented; G6-05 PWA manual review remains open); G7: **in progress** (G7-03 storage telemetry delivered; sleep acceptance 48490837769 captured two same-SHA reproducibility windows and five read-only profiles, but G7 retention and recovery scenario iterations remain open) |

> Словарь статусов как в `ROADMAP.md`: done / in progress / not started / open / partial / pending verification. Галочка `[x]` ставится только при наличии кода, автоматической проверки и записанного run ID.

**Статус GROUND на 2026-12-08 (G1 закрыта; product version 3.1.6).** G0-01 выполнен в 2.0.46; G0-02, G0-03, G0-06 и G0-08 — в 2.0.47; G0-07 и G0-09–G0-11 реализованы в 2.0.48; Biome fixture corrections выпущены в 2.0.49–2.0.53; nested probe работает внутри реального checkout; 2.0.54 исправляет генерацию исходных файлов; 2.0.55 ограничивает временный Knip project только nested fixture; 2.0.56 переносит в него intentional Knip ignores; 2.0.57 восстанавливает mental_simulation API; 2.0.58 добавляет controlled-execution CLI gates и Docker acceptance для benchmark/validate; 2.0.59 подключает gate helpers в CLI; 2.0.60 нормализует TypeScript-форматирование и синхронизирует Biome schema. 2.0.61 исправляет CLI acceptance harness: benchmark/validate проходят только с явным CONTROLLED_EXECUTION, allowlist и временным корнем. G0 закрыта на SHA `577c219edb22b38d487f15f60cb55ebf2b0a3c49`: Aether CI 47971783788, Capabilities 47971783810, Structure 47971784010 и Supply chain 47971783822 — все четыре зелёные. G0-04 подтверждена реальными benchmark/validate в Docker; G0-05: две серии по 10/10 успешных прогонов, CV 8,55 % и 3,02 %, объединённый CV 6,46 % (high-load flag=true в обоих запусках; калибровка отдельных метрик остаётся задачей G4). Nested-fixture/tooling probe зелёный. G0-01…G0-12 закрыты; G1-01 (идемпотентная миграция SQLite ledger schema) реализована в 2.0.63 и проверена; G1-02 (Pydantic Observation/Evidence/Profile contracts) реализована и проверена в 2.0.64; G1-03 (fixed allowlisted profile registry) реализована в 2.0.65; G1-04 реализована и проверена на SHA `64024be30a77bc9c5ceb659a807ccdb7cf036f5c` (Aether CI 47985186944, Capabilities 47985187116, Structure 47985186935, Supply chain 47985187012; workflow dispatch probe 47985358650); G1-05 реализована и проверена на SHA `83084b369ecf88e55057dc021cd1c76c7d52a7fd` (Aether CI 47986031919, Capabilities 47986031953, Structure 47986031894, Supply chain 47986031983; workflow dispatch probe 47986201817); G1-06 CLI (measure/ledger) реализована и проверена на SHA `26043fc90a28340b7d70f3c9d1ebca1979a52514` (Aether CI 47987275668, Capabilities 47987275617, Structure 47987275637, Supply chain 47987275591; workflow dispatch probe 47987457973). Первичный сбой из-за отсутствующего импорта `json` исправлен в 2.0.74. G1-07 corpus v0 добавлена в 2.0.76; первичный Aether CI прошёл 173 теста, но format gate выявил четыре TypeScript fixture-файла. 2.0.77 форматировала их в два пробела, но canonical TypeScript printer использует четыре; 2.0.78 применяла четыре пробела, но три файла всё ещё отличались quote style; TypeScript printer использует одинарные кавычки. 2.0.79 применяла single quotes и четыре пробела, но printer также удаляет пустые строки между top-level statements. 2.0.80 удаляет эти строки и обновляет digest. Exact-SHA verification pending. G1-08 реализована в 2.0.81: raw Reverse CLI output помещается в явный `<untrusted_data>` блок; вне блока передаются только enum `status` и числовой `exit_code`. Injection regression test добавлен. G1-09 реализована в 2.0.82: добавлена owner-команда `/ledger`, использующая bounded read-only ledger report; CLI и чат используют единый контракт. G1-10 реализована в 2.0.83: конфигурация `grounding.enabled: true` допускается только с `mode: shadow`; отсутствующая секция в legacy settings возвращает disabled. G1-11 реализована в 2.0.84: sleep workflow запускает `health`, `source_inventory` для `tests/aether/corpus` и вложенного `mini-project`, а сводка записывается в GitHub Actions job summary. Добавлен обязательный acceptance gate: все три JSON-ответа должны содержать `status=completed` и `observation.id`; иначе sleep job красный. G1-11 принята: sleep dispatch 48019937221 и Aether CI 48019704508 прошли на SHA `09e255fae8a04c086ae043522eba4dc962d81ab4`; Capabilities 48019704437, Structure 48019704400 и Supply chain 48019704471 также зелёные. Read-only ledger после persistence подтвердил три записи для этого SHA (`obs_742dd051eaa942e29fb2807073a4d75a`, `obs_dbcc9e5d4f6d4546aa37eebd40cefd97`, `obs_bbbe26d8a08d45b79dd4332356edee62`) с `host_class=gh-linux-x64-ubuntu26-20261129.15.1`. `grounding.enabled=true` только в shadow; `evolution_enabled=false`. G1-12 закрыта в 2.1.0; G2-01 и G2-02 закрыты; следующий этап — G2-03.

**Delivery checkpoint — 2026-12-08 (code SHA `174b0dd577bd4bccae1fbfe818a7f1432529a1c0`; state commit `36d67ea4844f78c02c92d1185ea7c887e117eff1`).** Structural indexing is now provenance-backed: `indexer@2` attaches E1 to structural nodes and hyperedges, rotates evidence on content changes, and is a no-op on an unchanged second pass. `repo_inspector.inspect_repository` delegates to the indexer while retaining the external-root compatibility path. The nightly sleep cycle indexes the real graph, evaluates it in shadow mode without writing proposed confidence back, checks I-1…I-7, compares confidence deltas and publishes a summary. Successful nightly run **48087436701** recorded 162/162 structural nodes with E1, 390 E1-backed edges, zero invariant findings, zero confidence discrepancies >0.2, and 5/5 scheduled read-only observations. The initial report was push-triggered and is telemetry only and does not close a unique scenario iteration. G3-06 now requires seven independent graph-verification scenario iterations, with complete E1 coverage, zero invariant findings and zero unexplained confidence discrepancies; additional per-iteration monitoring remains informative and does not replace scenario acceptance. The owner is notified before any shadow→active change.

The G4 pipeline now records M-01 build time inside the fixed Docker sandbox, M-02 test-suite time on the CI runner, M-03 benchmark, M-07 golden validation, and per-iteration M-04/M-05/M-06/M-08 read-only profile samples. Baselines are host- and code-fingerprint-scoped and calibrate only after each metric's registered minimum; quality-gate output is currently `insufficient_data`, as expected for the first run. Successful measurement run **48087436811** persisted the ledger; seeded 20+20 regression is wired for a tagged/manual run but is not yet accepted. G3/G4 phases remain **in progress**; source evolution remains disabled.

**G3/G4 repeated accelerated exact-SHA acceptance — 2026-12-09.** Second run `48363706820` on SHA `380b5fd2a4171af92b66a6d57c405ca09bb30dc5` repeated the results: G3 7/7 independent real-graph shadow evaluations, zero invariant violations; G4 28 controlled repetitions; all M-01…M-08 calibrated; seeded positive control detected regression; same-code control passed; no acceptance errors. State remains `PROVISIONALLY_ACCEPTED`; scenario-iteration evidence and long-term baselines remain open. Artifact: `aether-accelerated-g3-g4-48363706820`.

**Exact-SHA stabilization and sleep acceptance — 2026-12-09.** Code SHA `092e37706768454603fedd1609ba0d404baabcc4` passed Aether CI `48375770642`, Capabilities `48375770422`, Structure `48375770487`, Supply chain `48375770559`, exact-SHA remote dispatch acceptance `48376122475`, and the full Linux/Windows/macOS Node 22/24 matrix `48376603230`. Rollback guard acceptance `48378044058` passed; its negative child `48378073766` refused to roll back the non-evolution commit (expected fail-closed behavior; no rollback occurred). Exact-SHA sleep acceptance `48378128170` completed G3 shadow graph publication, G5 read-only evidence and two G7 same-SHA reproducibility windows with five read-only profiles. State-only commits: `e13f410f229f80415fc4f09251b674faf23e7d3a` and `b6041635ce1f5c7a35475bf727ff336320304a6f`. This manual acceptance is not a scheduled workflow run and does not satisfy G3's seven independent graph-verification scenario iterations, G5's seven independent shadow scenario iterations or G7's G7 retention and recovery scenario iterations. The G5 activation/rollback step was skipped; `owner_authorization_ref=null`, `mode=shadow`, and `evolution_enabled=false` remain unchanged.

---

## 1. Как идёт поставка

Текущая очередь исполнения — [корневой NEXT.md](../NEXT.md): четыре пакета, обязательное параллельное выполнение продуктовых задач и максимально возможного числа независимых verification iterations. Пакет закрывается только после выполнения задач, проверки точного SHA и зелёного CI. Детальные правила — в [AGENTS.md](../AGENTS.md).

### 1.1. Особенности процесса (учтены в планировании)

- Владелец не копирует и не загружает файлы в репозиторий. Изменения вносят ИИ-ассистенты через GitHub integration: небольшие безопасные изменения могут идти напрямую в `main`, а независимая или не прошедшая проверки работа — в короткоживущих ветках и PR. Все обновления используют expected SHA и fast-forward; force-push и переписывание истории запрещены (`AGENTS.md` §2).
- Предмерджевой проверки нет: проверка идёт после пуша в Actions. Поэтому каждая задача — маленький атомарный коммит, после которого `main` остаётся рабочим, а новые механизмы по умолчанию выключены или работают в «тени».
- Диагностика сбоев: ассистент читает результаты запусков (run ID, логи, `AI-DEBUG-SUMMARY.md`) через коннектор; если артефакт через коннектор недоступен, сводка передаётся в чат.
- Файлы в `aether/core/`, `aether/storage/`, `aether/llm/`, `aether/comms/`, `aether/config/`, `tests/aether/` и `.github/workflows/` защищены от **самомодификации Aether**, но вносятся внешним ассистентом прямым коммитом в `main`. Эти изменения помечены ниже значком 🔒.
- Новых npm-зависимостей нет (Reverse остаётся без изменений в runtime). Python-зависимости — только по явному решению.

### 1.2. Обязательный чеклист каждой фазы (Definition of Done фазы)

1. Код + автоматические тесты в `tests/aether/` и/или `tests/reverse/`.
2. Зелёные: **Aether CI**, **Capabilities** (Linux), **Structure**, **Supply chain**; для затронутых workflow — их собственный запуск.
3. Run ID каждого зелёного запуска записан в `ROADMAP.md` (блок *Status at a glance*) и в журнал фазы (§9).
4. Синхронизированы версии: `package.json`, `package-lock.json`, `src/core-version.ts`, `server.json`, `docs/ROADMAP.md`; запись в `CHANGELOG.md`.
5. Обновлены: `docs/ARCHITECTURE.md` («planned» → «implemented»), `docs/CAPABILITIES.md`, `README.md`, `docs/AETHER_*`.
6. Пройден чек «нет самомодификации защищённых путей» (существующие тесты остаются зелёными).
7. Зафиксированы ограничения фазы (что **не** доказано) в `CAPABILITIES.md`.
8. План отката фазы описан и проверен (§2, столбец «Откат»).
9. Все изменения фазы вносятся малыми атомарными коммитами через GitHub integration. Используйте короткоживущую ветку/PR, если компонент требует изоляции до проверки; прямой commit в `main` допустим для безопасной малой правки. Expected SHA, fast-forward и запрет force-push обязательны.
10. Новые механизмы по умолчанию выключены или в режиме «тень»; миграции и форматы обратно совместимы.
11. Если проверка после пуша красная, следующий коммит исправляет вперёд или откатывает revert-коммитом; фаза не закрывается, пока итоговый SHA не получил зелёные запуски.

### 1.3. Принцип «флаг → тень → боевой режим»

Каждый новый механизм сначала пишет данные «в тени» (не влияя на поведение пульса и чата), затем отображается владельцу, и только после накопления данных начинает влиять на кодлеты, драйвы и Critic. Это позволяет откатить влияние флагом `grounding.*` без потери накопленных данных. В модели прямой поставки без предмерджевой проверки принцип обязателен: код может попасть в `main` до того, как кто-то проверил его поведение, поэтому поведенческое изменение всегда отделено от вливания кода и включается отдельным коммитом по объективным критериям (G3-06, G5-07).

### 1.4. Вложенные каталоги разрешены

Любая вложенность допустима (`src/`, `tests/`, `aether/`, корпус). Прежние ограничения — плоский `src/` (`AGENTS.md` §2) и правила `tests/check-structure.mjs` (глубина, импорты «не покидают плоский `src/`») — снимаются в G0, **до** появления первого вложенного файла. Порядок: (1) обратно совместимое обновление инструментов и зелёные проверки на плоской раскладке; (2) тест-фикстуры вложенной структуры; (3) только затем вложенные файлы в продукте. Перенос существующих файлов в подкаталоги этим этапом не планируется.

---

## 2. Обзор фаз и единицы завершения

| Фаза | Результат | Требуемые verification iterations | Критерий закрытия |
|---|---|---:|---|
| **G0** | Контракты и инструменты | 0 активных; историческая приёмка | Сохранённые ADR и regression tests |
| **G1** | Измерения и Safety Ledger | 0 активных; историческая приёмка | Схемы, ledger и read-only acceptance |
| **G2** | Структурный индексатор и граф | 0 активных; историческая приёмка | Реальный граф, E1 evidence и invariants |
| **G3** | Движок доказательств и противоречий | 7 scenario iterations | Все 7 сценариев из G3 manifest прошли Critic и integrity verification |
| **G4** | Производительность и корректность | По registry: min_runs для каждой метрики плюс no-change controls | Baselines привязаны к текущему source fingerprint и runner class; шум и регрессии в пределах порогов |
| **G5** | Планировщик, кодлеты, драйвы и мотивационные сигналы | 8 scenario iterations | Все сценарии G5 прошли; runtime overhead ≤5s; нет determinism/owner-priority violations; owner approval отдельно |
| **G6** | Critic v2 и интерфейс владельца | 1 PWA acceptance iteration плюс зарегистрированные coverage/trust scenarios | Ручная PWA-приёмка владельцем и автоматические coverage/trust checks |
| **G7** | Retention, recovery и итоговая приёмка | 9 scenario iterations | Logical-time expiry и реальные storage/recovery сценарии подтверждены независимым evidence |

Точные счётчики G3/G5/G7 берутся из зарегистрированных scenario manifests. Для G4 количество итераций выводится из metrics.yaml (min_runs) и набора no-change controls; произвольная оценка не подставляется. G0–G2 остаются исторически принятыми фазами и не добавляют активные итерации в текущий backlog.

**Утверждённая интеграция внутренней мотивации (R&A 3.0, 2026-12-08).** Подробная спецификация: [AETHER_MOTIVATION.md](AETHER_MOTIVATION.md). Это расширение G5–G7, а не отдельный этап:
- **G5-10:** типизированные сигналы Knowledge Gap, Information Gain, Prediction Error, Novelty, Goal Relevance, Actionability, Resource Cost и Evidence Quality; все сигналы shadow-only.
- **G5-11:** предрегистрация прогнозов до измерений и noise-aware Prediction Error; surprise не является доказательством или самостоятельной наградой.
- **G5-12:** иерархия Owner/System/Development/Research Goals и генерация Research Goal предложений без права на самовольное исполнение.
- **G6-09:** структурированная Reflexion после существенных действий/неудач; уроки сохраняются как проверяемые гипотезы.
- **G7-09:** набор motivation-loop verification iterations: калибровка, повторяемость, novelty decay, no-action, бюджеты, отсутствие циклов и обходов Critic.

Готовность каждой фазы определяется только её сценариями, порогами качества, отрицательными проверками и evidence. Независимые workstreams можно выполнять параллельно; подключение компонента запрещено до прохождения его собственных gates и отдельного решения владельца. Source evolution не разрешается этой миграцией.

### 2.1. Параллельные дорожки (не блокируют этап)

| Дорожка | Содержание | Связь с этапом |
|---|---|---|
| **E-track** | Провальный дрил отката в одноразовом репозитории GitHub; пробный кандидат от модели в песочнице (оставшиеся условия R-21) | Независима. Пробный кандидат **не** запускается до завершения G4 (нужна внешняя метрика); дрил отката можно делать в любое время |
| **D-track** | Гигиена документации (устаревшая версия 2.0.19 в README; устаревшее описание процесса в README, `AGENTS.md`, `docs/GITHUB.md`; сжатие длинных разделов ROADMAP/AUDIT) | Закрывается по пути в каждой фазе (GR-20) |
| **Q-residual** | Остатки патча Q (в CAPABILITIES) | Вне этапа; не пересекается |

### 2.2. Граф зависимостей

```
G0 ──▶ G1 ──▶ G2 ──▶ G3 ──┐
        │                 ├─▶ G5 ──▶ G6 ──▶ G7
        └────────▶ G4 ────┘
```

G3 и G4 после G2 можно вести параллельно, если ассистентов/сессий достаточно; при линейном темпе порядок G3 → G4.

---

## 3. G0 — Разведка, контракты, процесс и вложенность (2.0.46)

**Цель.** Убрать допущения: точные сигнатуры CLI, формы вывода, возможности песочницы и ограничения раннеров; привести правила процесса и инструменты репозитория к прямой поставке ассистентами и вложенным каталогам. Поведение Aether и Reverse не меняется.

| ID | Задача | Результат | Закрывает |
|---|---|---|---|
| G0-01 | Одноразовый workflow/шаг CI, снимающий `reverse --help` и `--json`-вывод для: `doctor`, `analyzers`, `source`, `dependencies`, `binary` (на крошечном файле), `hotspots`, `compare`, `fixtures`, `benchmark`, `validate` | Каталог образцов в артефакте Actions | Q-2 |
| G0-02 | Положить подтверждённые образцы как golden в `tests/reverse/samples/` и написать схемы вывода по профилям (черновик) | Файлы + тесты «схема принимает образец, отвергает испорченный» | GR-02 (основа) |
| G0-03 | Выяснить, можно ли получить/сослаться на evidence Reverse из CLI (Q-1) | Запись в ADR | Q-1 |
| G0-04 | Проверить запуск `benchmark`/`validate` в Docker-песочнице при `REVERSE_MODE=CONTROLLED_EXECUTION` и точном allowlist (Q-3) | Запись в ADR; если не работает — запасной вариант | Q-3 |
| G0-05 | Серия «нулевых запусков» (одна команда ×10 на двух запусках Actions) для оценки шума раннера | Таблица CV по команде | RK-1 |
| G0-06 | ADR-решения: веса E0–E4, пороги, структура корпуса, место хранения артефактов, ретенция. Фиксируются ассистентом коммитом в `main`; владелец видит их в отчёте и может оспорить | `docs/AETHER_GROUNDING_DECISIONS.md` | Основа спецификации |
| G0-07 | Исправить дрейф документации (версия в README), внести этап GROUND в `ROADMAP.md` как «not started» | Документы | GR-20 (старт), RK-10 |
| G0-08 | Определить окончательный набор профилей для G1 (убрать непроверенные) | Обновлённая таблица §6.1 спецификации | Q-2 |
| G0-09 | Привести документы процесса к фактическому состоянию: `AGENTS.md` §2 (вложенные каталоги разрешены), §3 (прямая поставка в `main` ассистентами — постоянный режим, без веток, PR, ZIP и подтверждений), §3.0 (владелец не вносит файлы вручную); `docs/GITHUB.md` и README (убрать описание загрузки файлов через веб-интерфейс, ZIP-фолбэка и PR-проверок как основного пути) | Обновлённые документы | GR-20, GR-22 |
| G0-10 | Обратно совместимо подготовить инструменты к вложенности: `tsconfig.json` (`include` → `src/**/*.ts`), `knip.json`, `biome.json`, `tests/check-structure.mjs` (снять ограничение глубины и правило «импорт не покидает плоский `src/`», проверять импорты рекурсивно), `aether/skills/repo_inspector.py` (рекурсия), `aether/core/critic.py` 🔒 (матчер с явной семантикой `**`), паттерны `allowed_evolution_paths` | Зелёные Aether CI, Capabilities и Structure на плоской раскладке и на временной фикстуре с вложенными путями | GR-21, RK-11, RK-12 |
| G0-11 | Инвентаризация прочих скриптов и конфигов, читающих `src/` без рекурсии (`size-gate`, `quality-static`, `format-check`, `mcp-docs`, capability-suite, Stryker, Docker-песочница); поведение Reverse `source`/`binary` на вложенной фикстуре (Q-8) | Список «исправить / подтвердить, что не затронуто» в ADR | Q-7, Q-8 |
| G0-12 | Зафиксировать порядок: до первого вложенного файла в продукте все проверки зелёные на обновлённых инструментах (запись run ID в журнал G0) | Запись в журнале G0 | RK-11 |

**Результаты и выход.**
- [x] Образцы вывода команд приложены к зелёному запуску, run ID записан (47907750608; artifact 16100115483).
- [x] ADR зафиксированы в `main` (`docs/AETHER_GROUNDING_DECISIONS.md`, 2.0.47).
- [x] Спецификация обновлена до версии 1.2 с учётом найденных расхождений (G0-08).
- [x] `AGENTS.md`, `docs/GITHUB.md`, README описывают фактический процесс (прямая поставка ассистентами) и разрешённую вложенность.
- [x] Инструменты принимают вложенные каталоги: временная вложенная фикстура зелёная на Aether CI 47971783788; Capabilities 47971783810 и Structure 47971784010 зелёные на том же SHA.
- [x] G0-04: controlled benchmark + golden validation прошли в Docker на Aether CI 47971783788 (повторно на 47971220087).
- [x] G0-05: 10/10 прогонов на каждом из двух Aether CI; CV 8,55 % и 3,02 %, pooled CV 6,46 %. High-load flag остаётся оговоркой, G4 калибрует шум по каждой метрике.
- [x] G0-12: четыре обязательных workflow зелёные на одном SHA `577c219edb22b38d487f15f60cb55ebf2b0a3c49`.
- [x] Критерий качества выхода: ни одна «уточнить»-строка в спецификации не остаётся без решения «включить / исключить».

**Риски фазы.** Сигнатуры отличаются от ожиданий (RK-7) — это нормальный исход; профиль просто исключается или переопределяется. Инструменты репозитория могут сломаться на вложенности (RK-11): правки вносятся мелкими обратно совместимыми коммитами, красный запуск исправляется вперёд или откатывается revert-коммитом.

---

## 4. G1 — Мост измерений и леджер (2.1.0)

**Цель.** Любое действие Aether над Reverse оставляет проверяемую запись `Observation`. Пока только read-only профили.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G1-01 | 🔒 Миграция БД: `schema_version`, `measurement_runs`, `observations`, `metric_samples`, `evidence`, `contradictions`, `measure_queue`, `baselines` (идемпотентно) | `aether/storage/db.py` | повторный запуск миграции; сохранение существующих данных |
| G1-02 | Pydantic-модели `Observation`, `Evidence`, `Profile` | `aether/storage/schemas.py` 🔒 | round-trip, валидация диапазонов |
| G1-03 | `profiles.py`: `health`, `analyzers`, `source_inventory`, `dependencies`, `binary_header` (по итогам G0) | `aether/bridge/` | схемы против golden-образцов G0 |
| G1-04 [x] | `measurement.py`: запуск профиля, нормализация путей, лимиты, статусы, запись `Observation`, дайджест | `aether/bridge/` | негативные тесты §6.2; Aether CI 47985186944 |
| G1-05 [x] | Сохранить `reverse_adapter.run_reverse` обратно совместимым; обновить `test_adapter.py` (новый список профилей, старый контракт не ломается) | `aether/bridge/`, `tests/reverse/` | тест «`optimize` по-прежнему `rejected`»; Aether CI 47986031919 |
| G1-06 [x] | `main.py`: `--mode measure --profile`, `--mode ledger` | `aether/main.py`, `aether/storage/db.py` | CLI-тесты, `--dry-run`, read-only SQLite ledger; Aether CI 47987275668 |
| G1-07 [x] | Корпус v0: `mini-project/` (с вложенными подкаталогами), `build_corpus.py` (генерация заголовков ELF/PE/Mach-O) | `tests/aether/corpus/` 🔒 | детерминизм дайджестов (GR-17) |
| G1-08 [x] | Недоверенные данные: обёртка «untrusted» для всего, что идёт из вывода Reverse в промпты | `aether/core/loop.py` 🔒 | тест GR-19 |
| G1-09 [x] | Команда `/ledger` (read-only отчёт) | `aether/comms/` 🔒, `main.py` | контрактный тест |
| G1-10 [x] | Расширение `settings.yaml` блоком `grounding:` (флаг `enabled` по умолчанию `true` только для режима записи в тени) | `aether/config/` 🔒 | `test_config.py` |
| G1-11 [x] | Scenario-based shadow collection: health + corpus + nested mini-project; persist-before-gate и read-only ledger acceptance | `.github/workflows/` 🔒 | sleep 48019937221 success; 3 persisted observations; exact-SHA CI green |
| G1-12 [x] | Документация и синхронизация версий 2.1.0; owner-authorized T2-07 rollback parity pull-forward | docs, scripts, tests | чеклист §1.2 + parity tests + real rollback run 48019109786 |

**Выход фазы.**
- [x] GR-01, GR-02, GR-17 (частично), GR-19 — закрыты.
- [x] Каждый shadow iteration пишет наблюдения; `/ledger` их показывает.
- [x] Новые измерения и ledger не вызываются из `--mode pulse`; `test_pulse_mode_does_not_call_measurement_or_ledger` проверяет изоляцию pulse path.
- [x] Ни одной записи в граф на этой фазе (только леджер): state commit изменил только `aether/memory/memory.db`; граф — 93 узла, 0 гиперрёбер.

**Что остаётся недоказанным после G1.** Измерения производительности; влияние на кодлеты; связь наблюдений с графом.

---

## 5. G2 — Структурный индексатор и граф v2 (2.1.1)

**Цель.** Наполнить граф реальными, проверяемыми структурными фактами о Reverse без LLM.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G2-01 [x] | 🔒 Расширить схемы: типы узлов `test`, `mcp_tool`, `cli_command`, `measurement`; связи `tested_by`, `exposes`, `measured_as`, `regressed_by`; поля `origin`, `status`, `evidence_ids`, `content_hash` | `schemas.py` | совместимость с v1 |
| G2-02 [x] | 🔒 Граф v2: загрузчик v1→v2, запись, атомарность, лимит размера (шардирование — заглушка до необходимости) | `aether/core/hypergraph.py` | чтение пустого v1; идемпотентная миграция |
| G2-03 [x] | `structural_indexer.py`: рекурсивный обход `src/**/*.ts`, хеши, импорты (`./`, `../`, `index.ts`), экспорты, регистрации MCP/CLI, связи с тестами; узлы по полному пути; метод версионируется (`indexer@3`); тестовые `dist/*.js` импорты нормализуются в `src/*.ts`, MCP-узлы берутся из `mcp-tools-*.ts` | `aether/skills/` | golden на корпусе и на срезе `src/`; вложенная фикстура (одноимённые файлы, симлинк-цикл) |
| G2-04 [x] | Каждый структурный факт → E1 с `input_hash`; E1 обновляется при смене content hash, неизменённый проход — no-op | `aether/skills/structural_indexer.py` | `test_structural_e1.py`; Aether CI 48087436775 |
| G2-05 [x] | `repo_inspector.inspect_repository` делегирует индексатору; поля `indexed/total/coverage` и внешний source-root API сохранены | `aether/skills/repo_inspector.py` | Aether CI 48087436775 |
| G2-06 | `--mode index [--full]` и `/graph` с отображением `confidence/origin/evidence` | `main.py`, comms 🔒 | контрактные тесты |
| G2-07 [x] | Инварианты I-1…I-7 проверяются тестами и в nightly shadow report на реальном графе | `aether/core/evidence.py`, sleep workflow | Aether sleep 48087436701: 0 findings |
| G2-08 [x] | Каждый consolidation iteration обновляет структурный граф и публикует отчёт | `.github/workflows/aether_sleep.yml` | Aether sleep 48087436701 success |
| G2-09 [x] | Документация, версия 2.1.1 | docs | docs/capabilities/structure accepted on 3.1.5 |

**Выход фазы.**
- [x] K-1: 100 % `src/**/*.ts` (162/162) — узлы с E1-доказательством (Aether sleep 48087436701).
- [x] I-1…I-7 выполняются на реальном графе (Aether sleep 48087436701: 0 findings).
- [x] Повторный `index` без изменений даёт нулевой diff (K-5; `test_structural_indexer_attaches_e1_and_is_incremental_noop`).
- [x] `reverse_mastery` в этой фазе остаётся 0 по новому определению (нет поведенческих доказательств) — это ожидаемо и фиксируется в отчёте, чтобы не имитировать прогресс.

**Ограничения (запись в CAPABILITIES).** Разбор текстовый; динамические импорты и реэкспорты могут быть не учтены; уверенность E1 ограничена 0.8.

---

## 6. G3 — Движок доказательств и противоречий (2.1.2)

**Цель.** Уверенность в графе вычисляется из доказательств по §4 спецификации и защищена от «накачки» моделью.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G3-01 [x] | 🔒 `aether/core/evidence.py`: классы E0–E4, формула `1 − Π(1 − w·q)`, дедупликация `(method, input_hash)`, `q_fresh`, `q_age` | core | Aether CI 48157699518 success (3.1.5); formula/freshness/age/dedup regression suite |
| G3-02 [x] | 🔒 Потолок 0.30 для рёбер только с E0; добавление гипотез LLM только как `origin=hypothesis` | core, `memory.py`/`loop.py` | GR-06 E0-cap regression test; Aether CI 48157699518 success |
| G3-03 [x] | 🔒 Устаревание: смена `content_hash` → `status=stale`, постановка в `measure_queue` | core | GR-07 stale propagation regression test; Aether CI 48157699518 success |
| G3-04 [x] | 🔒 Противоречия: запись, снижение `coherence`, приоритет 1.0, ручное закрытие через `/ledger resolve <id> <reason>` | core, comms | owner-authorized `/ledger resolve` tests; Aether CI 48157699518 success |
| G3-05 [x] | Shadow-оценка без записи в граф; сравнение прежней/предлагаемой уверенности и отчёт дельт | `aether/core/sleep_engine.py` | Aether sleep 48087436701: 0 delta >0.2 |
| G3-06 | Переключение `grounding.engine`: `shadow` → `active` только после 7 уникальных graph-verification scenario iterations; 100% E1 для структурных узлов; 0 нарушений I-1…I-7 и 0 расхождений confidence > 0.2. Повтор одного сценария не увеличивает покрытие. Отдельный коммит, журнал и уведомление владельца; возврат флага в `shadow` обязателен и проверяем | config 🔒 | новый soak-report gate |
| G3-07 [x] | Исключить гипотезы из `spreading_activation` по умолчанию (I-3) | `hypergraph.py` 🔒 | `test_hypothesis_edges_are_excluded_from_spreading_activation_by_default` |
| G3-08 [x] | Документация, версия 2.1.2 | docs | synced 3.1.6 |

**Выход фазы.**
- [x] GR-05, GR-06, GR-07, GR-08 закрыты.
- [x] K-4 достигнут: нет рёбер `confidence > 0.5` без доказательства ≥ E1 (I-2 real-graph report, 0 findings).
- [x] Тест «модель не может поднять уверенность выше 0.30 без внешнего доказательства» зелёный.
- [ ] Критерии G3-06 выполнены, режим переведён в `active` отдельным коммитом, переключение записано в журнале.

---

## 7. G4 — Измерение производительности и корректности (2.2.0)

**Цель.** Появляется внешний, независимый от эволюции набор проверок: корректность на golden и производительность с шумовыми порогами.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G4-01 [x] | Корпус v1: `bench/` (CPU-, I/O-, startup-сценарии), `expected/` (golden для `validate`) | `tests/aether/corpus/` 🔒 | детерминизм |
| G4-02 [x] | 🔒 `aether/config/metrics.yaml`: M-01…M-08, шумовые пороги, число прогонов, CV | config | валидация схемы |
| G4-03 | `bench_cli`, `validate_golden` и M-01 `ci_build` выполняются в фиксированной Docker-песочнице; M-02 `ci_test` — фиксированный CI test-suite runner | `aether/bridge/` | run 48161753794 выявил M-01 CV 12.03%; 3.1.9: 21-sample calibration + 14+14 no-change control; exact-SHA rerun pending |
| G4-04 [x] | Медиана/MAD/ДИ, CV, host/code-fingerprint-scoped `baselines`, статус `noisy`; baseline `min_runs=21` для M-01/M-04/M-06; M-01 same-code `control_min_runs=14`, M-04/M-06=10; live candidate comparison остаётся на полном `min_runs` | bridge/core 🔒 | M-01 expanded-window tests in 3.1.9; accelerated exact-SHA G4 run 48361501728 passed; long-term acceptance open |
| G4-05 [x] | Детектор регрессий; E3 требует `min_runs` реестра (M-03: 7) на одном host/repo/code fingerprint и CV в пороге | core 🔒 | E3 provenance/min_runs tests; Aether CI 48157699518 success (3.1.5) |
| G4-06 [x] | 🔒 `aether_measure.yml`: ежедневное расписание + `workflow_dispatch`, Docker sandbox, артефакты 30 дней, ledger persistence и общий concurrency lock | workflows | measurement run 48087436811 success |
| G4-07 [x] | Серия повторных zero-change запусков; CV/noise calibration по каждому metric/host; пороги не ослаблять без отчёта | config 🔒 | G4 run 48138960773: 20 real no-change observations split 10+10; same-code gate passed |
| G4-08 [x] | Seeded regression: 20 interleaved baseline + 20 candidate; +25% workload detected on real runner | workflows | Run 48088689459: +32.3%, CV 3.74%/5.06%, `regression`, not noisy |
| G4-09 [x] | Гейт качества вычисляется и выводится; на первой серии корректно сообщает `insufficient_data` | core 🔒 | measurement run 48087436811 |
| G4-10 [x] | Ретенция 90 дней, суточные сводки, сохранение evidence-linked observations и лимит БД 8 МиБ (GR-16) | storage 🔒 | schema v2 idempotent compaction/size tests; Aether CI 48157699518 + measurement 48156640890 success |
| G4-11 [x] | Документация, версия 2.2.0 | docs | synced 3.1.6 |

**Выход фазы.**
- [ ] GR-03, GR-09, GR-10, GR-15, GR-17, GR-18 закрыты.
- [ ] K-6: ≥ 5 из 6 perf-метрик с CV ≤ 10 % либо корректно помечены `noisy`.
- [ ] K-7: детектор — обнаружение ≥ 95 % при ложных срабатываниях ≤ 5 % (20 + 20 запусков).
- [ ] Метрики корректности M-07, M-08 зелёные на базовом коммите.
- [ ] Первый E-track-кандидат **разрешён к планированию** (но не к включению эволюции).

**Предупреждение для владельца.** Если шум раннеров не позволяет стабильно измерять perf-метрики, этап не останавливается: гейт опирается на метрики корректности, а perf-метрики остаются информационными (запись в CAPABILITIES). Это штатный, а не аварийный исход.

---

## 8. G5 — Планировщик, реальные кодлеты, драйвы (2.2.1)

**Цель.** Внимание и мотивация Aether начинают зависеть от реальных данных.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G5-01 [x] | 🔒 `aether/core/planner.py`: приоритет по §8.2, бюджет запуска, детерминированные тай-брейки, запись `planned_json` | core | GR-11; Aether CI 48157699518 success (3.1.5) |
| G5-02 [x] | 🔒 `NoveltyScorer` (Jaccard по последним 20 эпизодам) | `attention.py` | `test_cognition.py`; Aether CI 48245804697 (299 passed) |
| G5-03 [x] | 🔒 `ReverseAnomalyCodelet` на данных леджера (регрессии, противоречия, серии отказов) | attention | `test_cognition.py`; Aether CI 48245804697 |
| G5-04 [x] | 🔒 `CuriosityCodelet`/`HomeostasisCodelet` по очереди и границам драйвов | attention | `test_cognition.py`; Aether CI 48245804697 |
| G5-05 [x] | 🔒 Реальные драйвы: `reverse_mastery`, `allowlist_mastery`, `coherence`, `efficiency`, `curiosity` | `homeostasis.py` | `test_cognition.py` ручной расчёт/свежесть E1; Aether CI 48245804697 |
| G5-06 | Реализация завершена; итерационная приёмка открыта. Реализован `grounding.codelets=shadow`: независимый replay legacy/shadow ranking, уникальные pulse run IDs, diff победителей/overlap/drive deltas, latency и owner-priority telemetry; evaluator требует eight unique G5 scenario iterations, zero determinism/owner-priority violations and ≤5s overhead и ≤5s overhead. Семидневный мониторинг собирается отдельно и не блокирует ограниченный переход | `aether/core/attention.py`, `loop.py`, `sleep_engine.py` | Aether CI 48253594167 (306 passed); scenario-iteration evidence ещё не накоплен |
| G5-07 | Автоматизация готова; фактическое переключение и итерационная приёмка открыты. Реализован owner-authorized gate: только после all eight required G5 scenario iterations required independent scenario coverage, eight registered G5 scenario iterations, нулевых pipeline/determinism/owner-priority failures и overhead ≤5s workflow делает отдельный commit `active`, пишет `aether/state/g5_codelet_activation.json`, уведомляет владельца; при stale/failed gate — отдельный rollback commit в `legacy`. Runtime всегда возвращает legacy selection, если gate закрыт или owner message проигрывает. rolling iteration monitor продолжает работать в фоне | `aether/core/g5_activation.py`, `.github/workflows/aether_sleep.yml`, `aether/config/settings.yaml` | Aether CI 306 passed; G5 activation remains blocked until all 8 registered scenario iterations pass and separate owner authorization is verified; текущий mode=`shadow`, owner authorization reference отсутствует/не подтверждён |
| G5-08 | Verification-iteration trigger: `measure --plan` в рамках бюджета 20 мин | workflows 🔒 | замер времени |
| G5-09 | Документация, версия 2.2.1 | docs | чеклист §1.2 |
| G5-10 [x] | 🔒 Типизированные сигналы Knowledge Gap, Information Gain, Prediction Error, Novelty, Goal Relevance, Actionability, Resource Cost, Risk, Evidence Quality; `allowlist_mastery` отдельно от `reverse_mastery`; deterministic shadow ranking | `aether/core/motivation.py`, `attention.py`, `homeostasis.py` | Aether CI 48154885560; Capabilities 48154885605; Structure 48154885665; Supply chain 48154885850 (3.1.3) |
| G5-11 [x] | Предрегистрация M-05 duration forecast до измерения; MAD/registry noise floor, normalized Prediction Error, геометрический novelty decay с floor 0.05 | planner/ledger | Aether CI 48159236958; Capabilities 48159236788; Structure 48159236792; Supply chain 48159236749; measurement 48159237117 (3.1.6) |
| G5-12 [x] | Иерархия Owner/System/Development/Research Goals в `goal_records`; Research Goal — proposal-only, требует parent, safe method, budget и stop condition; owner approval не даёт execution authority | `aether/core/goals.py`, storage | schema v4 + hierarchy/authorization tests in 3.1.7; exact-SHA checks passed in 3.1.8: Aether CI 48162095167, Capabilities 48162100796, Structure 48162106170, Supply chain 48162110361 |

**Выход фазы.**
- [ ] GR-11, GR-12 закрыты.
- [ ] K-2 ≥ 0.40 промежуточно (итоговый порог 0.60 — на G7); K-3 растёт по неделям.
- [ ] Пульс не медленнее более чем на 5 с; verification-iteration plan ≤ 20 мин (K-8).
- [ ] Критерии G5-07 выполнены, переключение записано в журнале.

---

## 9. G6 — Critic v2 и интерфейс владельца (2.3.0)

**Цель.** Решения Critic опираются на граф и базы; владелец видит, что именно измерено и насколько этому можно верить.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G6-01 [x] | 🔒 Critic v2: условие `no_baseline`, риск по графу, структурное сопоставление с рефлексиями, логирование компонентов оценки, ссылки на доказательства | `critic.py` | Aether CI 48138960868 (164 tests); Capabilities 48138960711; Structure 48138960740; Supply chain 48138960628 |
| G6-02 [x] | 🔒 Требование: `expected_effect` ссылается на метрику реестра (изменение схемы/промпта `experiment.py`) | experiment/schemas | Aether CI 48138960868 (164 tests); Capabilities 48138960711; Structure 48138960740; Supply chain 48138960628 |
| G6-03 [x] | `/measure` (read-only, ≤ 5 наблюдений, ≤ 60 с, лимит частоты) | comms 🔒 | `test_g6_owner_commands.py`; Aether CI 48245804697 |
| G6-04 [x] | `/coverage`, расширенный `/graph`; три категории ответов: измерено / выведено / гипотеза | comms 🔒, main | `test_g6_owner_commands.py`, `test_trace_owner_reports.py`; Aether CI 48245804697 |
| G6-05 | Отчёт в PWA: компактная карточка «покрытие и доверие» (без токенов и секретов); данные из ответа Worker/Actions | `aether-ui/` | `node --check`, ручной просмотр |
| G6-06 [x] | Per-iteration report: what was measured, что устарело, открытые противоречия, топ-5 «слепых» модулей | sleep/comms | `test_sleep_soak.py`; Aether CI 48245804697 |
| G6-07 [x] | Гейт §7.2 показывается в отчётах (не блокирует) | core | `test_sleep_soak.py`; Aether CI 48245804697 |
| G6-08 | Документация, версия 2.3.0 | docs | чеклист §1.2 |
| G6-09 [x] | Структурированная Reflexion `reflexion@1`: прогноз → результат → причина с uncertainty → lesson → applicability; Critic учитывает только релевантные, неистёкшие E1+ lessons с uncertainty ≤0.5 и блокирует при open contradiction | `aether/core/reflexion.py`, `critic.py` | implementation 3.1.8; exact-SHA checks passed on 3.1.8: Aether CI 48162095167, Capabilities 48162100796, Structure 48162106170, Supply chain 48162110361 |
| G6-09 | Структурированная Reflexion: прогноз → результат → причина с неопределённостью → урок → область применимости; Critic проверяет релевантность и противоречия урока | memory/critic/sleep | тесты на неудачах, ложных выводах и повторном применении урока |

**Выход фазы.**
- [ ] GR-13, GR-14, GR-18, GR-19 закрыты.
- [ ] Любая гипотеза без свежей базы отклоняется (K-11 = 100 % на тестовом наборе).
- [ ] Владелец прошёл сценарии: `/measure`, `/coverage`, `/ledger`, `/graph` в приватном чате и в Issues, результат записан.

---

## 10. G7 — Стабилизация и приёмка этапа (2.3.x)

**Цель.** Доказать устойчивость в retention/recovery сценариях и принять решение, пригоден ли набор метрик как основа для эволюции.

| ID | Задача | Результат |
|---|---|---|
| G7-01 | Retention/recovery scenario iterations: все 9 уникальных G7 retention/recovery scenarios пройдены; каждый сбой объяснён; все сбои зафиксированы в леджере и объяснены | K-10 |
| G7-02 | Повторные калибровочные «нулевые» запуски; перенастройка порогов, если дрейф | Обновлённый `metrics.yaml`, запись в журнал решений |
| G7-03 | Проверка роста хранилища (память, граф, артефакты) | K-9, при необходимости включение шардирования |
| G7-04 | Проверка воспроизводимости на двух независимых запусках одного коммита | K-5 |
| G7-05 | Аудит принципов P-1…P-8: нет путей, где LLM повышает уверенность без доказательства; нет утечек недоверенного текста в промпты | Запись в `AUDIT.md` (новая строка аудита) |
| G7-06 | Итоговый отчёт о границах: что измерено, где, с какой уверенностью; какие метрики `noisy`; известные ограничения индексатора | `docs/AETHER_GROUNDING_REPORT.md` |
| G7-07 | Решение go/no-go по подключению гейта §7.2 к конвейеру эволюции (отдельный этап, не часть GROUND). Это продуктовое решение владельца, а не подтверждение поставки кода | Запись владельца |
| G7-08 | Финальная синхронизация документации и версий | чеклист §1.2 |
| G7-09 | Shadow soak мотивационного контура: калибровка, ранжирование, novelty decay, no-action, бюджеты, отсутствие повторяющихся циклов и обхода Critic; active-read-only только по отдельному решению владельца | Отчёт G7 с run IDs; source evolution не включается |

**Выход этапа.** См. §12 (критерии приёмки) и §15 спецификации.

---

## 11. Контрольные точки (milestones) и показатели по фазам

| Веха | После фазы | Что должно быть видно владельцу |
|---|---|---|
| **M1 «Первое наблюдение»** | G1 | `/ledger` показывает реальные наблюдения Reverse с хостом, временем и дайджестом |
| **M2 «Граф ожил»** | G2 | В графе сотни реальных рёбер с доказательствами E1; `/graph` отвечает по существу |
| **M3 «Доверие считается»** | G3 | Каждое ребро показывает уверенность и её источник; гипотезы LLM помечены и ограничены |
| **M4 «Есть линейка»** | G4 | Каждая measurement iteration даёт метрики корректности и производительности с базами и шумом |
| **M5 «Aether сам выбирает, что мерить»** | G5 | План каждой measurement iteration собирается планировщиком; драйвы отражают реальность |
| **M6 «Critic видит данные»** | G6 | Гипотезы без базы отклоняются; отчёты разделяют «измерено/выведено/гипотеза» |
| **M7 «Приёмка»** | G7 | KPI достигнуты, отчёт о границах, решение go/no-go |

Ожидаемая динамика KPI (ориентиры, не обещания):

| KPI | G2 | G3 | G4 | G5 | G6 | G7 |
|---|---|---|---|---|---|---|
| K-1 покрытие индексатором | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| K-2 `reverse_mastery` | 0 | 0 | 0.10–0.25 | ≥ 0.40 | ≥ 0.50 | **≥ 0.60** |
| K-3 `allowlist_mastery` | 0 | 0 | 0.20–0.40 | ≥ 0.60 | ≥ 0.80 | **≥ 0.90** |
| K-4 происхождение рёбер | — | 100 % | 100 % | 100 % | 100 % | 100 % |
| K-7 детектор регрессий | — | — | ≥ 95 % / ≤ 5 % | то же | то же | то же |
| K-10 дни подряд без сбоев | — | — | — | 3–7 | 7–10 | **≥ 14** |

(Рост `reverse_mastery` в G4–G6 происходит за счёт поведенческих доказательств: измерений и связей `tested_by`. Если в G4 прирост окажется ниже ориентира, это сигнал расширить корпус или связи с тестами, а не ослабить определение метрики.)

---

## 12. Критерии приёмки этапа и условия остановки

### 12.1. Приёмка

1. Выполнен чеклист §1.2 для всех фаз G0–G7.
2. Достигнуты K-1…K-11; каждое значение подтверждено запуском Actions с run ID в `ROADMAP.md`.
3. ADR и итоговый отчёт о границах (G7-06) зафиксированы в `main`; решение go/no-go — запись владельца (G7-07).
4. `evolution_enabled: false` не менялся.

### 12.2. Условия остановки / пересмотра плана

| Триггер | Реакция |
|---|---|
| В G0 выясняется, что ключевые профили недоступны (например, `binary` не работает на крошечном корпусе) | Исключить профиль, скорректировать корпус и KPI, зафиксировать в ADR |
| В G4 CV ≥ 10 % для большинства perf-метрик после калибровки | Перевести perf-метрики в информационные, опереть гейт на корректность (штатный исход) |
| Рост `memory.db`/графа выше 10 МиБ раньше G7 | Включить шардирование и сводки раньше плана, до продолжения фаз |
| Две подряд фазы закрываются с превышением оценки > 50 % | Остановка, пересмотр объёма, сокращение MUST-набора по согласованию с владельцем |
| Обнаружен путь, по которому LLM повышает уверенность без доказательства, или недоверенный текст попадает в промпт | Блокирующий дефект: исправить до продолжения; внести строку в `AUDIT.md` |
| Лимиты Gemini/Actions мешают работе | Новый функционал LLM не использует (NR-03); при нехватке минут Actions — сократить частоту `aether_measure.yml` |
| Красная проверка | Блокирует подключение и дальнейшие изменения затронутой поверхности до fix-forward/revert; независимые workstreams продолжаются изолированно, не маскируя красный статус (RK-9) |
| Инструмент репозитория не принимает вложенность | Не создавать вложенные файлы в продукте до исправления инструмента; обратно совместимая правка (G0-10) или запись ограничения в ADR (RK-11) |

---

## 13. План закрытия по verification iterations

| Workstream | Обязательные итерации | Следующий результат |
|---|---:|---|
| G3 | 7 | Закрыть каждый уникальный graph-verification scenario из manifest |
| G4 | По metrics.yaml | Получить min_runs для каждой метрики, выполнить no-change controls и подтвердить шум |
| G5 | 8 | Закрыть selection, authority, owner priority, overhead, capacity, drive replay, pipeline failure и runtime-safety scenarios |
| G6 | 1 manual PWA acceptance + coverage/trust scenarios | Сохранить owner-verified browser acceptance и автоматические отчёты |
| G7 | 9 | Закрыть logical-time retention и реальные storage/restart/crash/backup/recovery scenarios |
| TRACE T0-07 | 1 полный end-to-end candidate verification cycle | Получить точный candidate/pushed SHA и полный remote-check set; только отдельный owner-authorized controlled trial |
| TRACE T1 | 7 unique complete verification cycles | Ноль PV violations, совпадение с GROUND и независимые run IDs |
| TRACE T2-03 | 7 acceptance scenarios | Positive/negative exact-candidate matrix с preregistration и independent Critic |
| TRACE T3–T8 | Scenario inventory required | Сначала зафиксировать проверяемые сценарии и зависимости, затем считать оставшиеся итерации |

Следующая итерация выбирается из next_iterations в launch-gate report. Проваленный, дублированный, неподписанный или не прошедший Critic run не закрывает сценарий. Logical time используется только для моделируемых таймеров/expiry; storage reopen, restart, crash/WAL recovery и backup restore требуют real infrastructure evidence.



## 18. Package 1 integrity and recovery follow-up (2026-12-10; product 3.1.28)

- Accelerated run 48490179256 passed seven independent G3 graph checks with zero invariant violations. It did not provide the seven distinct signed/Critic-reviewed G3 scenario iterations.
- The same run failed G4: M-04, M-05 and M-06 were classified noisy, and the same-code no-change gate did not pass. The earlier successful G4 control run 48489069225 remains historical evidence only; thresholds are unchanged.
- Aether Sleep 48490837769 completed two same-SHA reproducibility windows and the read-only G7 capture. Those windows do not replace the nine registered G7 scenarios.
- Added a G7 corrupt-database negative regression. Snapshot telemetry must fail closed and leave the corrupted database bytes unchanged.
- Iteration manifests now require Ed25519 verification against the pinned Actions public-key variable. The signing payload binds gate, scenario, iteration/run IDs, source SHA, evidence IDs/digest, time model and Critic result. Missing key material, tampering, duplicate scenarios and reused evidence IDs are rejected.
- Owner configuration remains required: Actions secret `AETHER_ITERATION_SIGNING_PRIVATE_KEY` and matching Actions variable `AETHER_ITERATION_TRUSTED_PUBLIC_KEY`. No gate is promoted by this change; G3/G5/G7 stay in progress and G5 stays shadow.


## Package 1 — current security and deployment parity (2026-12-10)

The current Aether security posture has two distinct trust boundaries: (1) static Owner Console assets are public and contain only non-secret runtime routing configuration; (2) chat messages and owner mutations are private Worker API data and require an authenticated owner session. Missing API configuration fails closed, and the UI has no GitHub Issues fallback. The Worker webhook uses fail-closed secret validation, constant-time comparison, bounded JSON parsing and duplicate-reply protection. Successful deployment runs `48511531099` (Worker) and `48511531273` (Pages) on SHA `42ffbdbf7ba4bf399060b7907dc48a78306638a3` establish deployment only; owner OAuth and private send/reply remain unverified until the owner performs the manual acceptance.

GROUND iteration signatures use a pinned Actions public-key variable, not a key embedded in the manifest. The matching private key must remain an Actions secret. Until the owner provisions both values and the exact-SHA signature tests run, scenario evidence cannot be treated as accepted. G5 remains shadow and `evolution_enabled=false`.


## Package 1 transport and signature integration checkpoint — 2026-12-10

Private chat deployment is complete on the current deployed UI SHA: Worker `48511531099` and Pages `48511531273` succeeded. The PWA now reconciles messages incrementally and preserves reading position; owner OAuth and private send/reply acceptance remain manual. The iteration verifier and Ed25519 signer helper are implemented, but the dedicated artifact-to-signing workflow is not yet connected. G3/G5/G7 scenario evidence therefore remains pending. G4's latest accelerated run `48490179256` failed M-04/M-05/M-06 noise/same-code checks at unchanged limits. G5 remains shadow and `evolution_enabled=false`.


## Pinned G4 runner result — 2026-12-10

The accelerated G3/G4 workflow is pinned to `ubuntu-24.04` so runner-image drift does not contaminate the host-specific baseline. Run `48518198484` on SHA `6a0ba6bac0731b7eb499422dea9ffa7589bf6bff` passed all seven independent G3 graph evaluations, all eight G4 metric calibrations and the same-code no-change control. `max_cv=0.10` and all metric thresholds are unchanged. This is accelerated acceptance evidence only; registered signed G3/G5/G7 scenarios and long-term baselines remain required.
