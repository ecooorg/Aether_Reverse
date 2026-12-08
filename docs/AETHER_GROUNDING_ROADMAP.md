# Aether Grounding — дорожная карта этапа GROUND (фазы G0–G7)

| Поле | Значение |
|---|---|
| Документ | `docs/AETHER_GROUNDING_ROADMAP.md` |
| Версия документа | 1.1 (учтены прямая поставка ассистентами в `main` и разрешение вложенных каталогов; см. §17) |
| Дата | 2026-12-08 |
| Парный документ | `docs/AETHER_GROUNDING_SPEC.md` (требования GR-xx, KPI K-x, инварианты I-x, риски RK-x) |
| Старт от | Reverse / Aether **2.0.45**, `evolution_enabled: false` |
| Результат | **2.3.0** — Aether с рабочим леджером измерений, графом на доказательствах, реальными кодлетами/драйвами и Critic v2 |
| Статус фаз | **G0: done**; **G1: done**; G2: **in progress** (G2-04 accepted); G3: **in progress** (48h/3 consecutive scheduled-night gate; 0/3 scheduled reports so far; accelerated 7/7 graph checks passed; seven-day monitoring continues non-blocking); G4: **in progress** (20-sample same-code run 48134790322 exposed M-04/M-06 noise in the 7-sample calibration window; M-04/M-06 baseline min_runs=21 and same-code control_min_runs=10; candidate comparisons retain 21 per arm; CV threshold unchanged; rerun pending); G5: **in progress**; G6: **in progress** (Critic v2 shadow implementation); G7: **not started** |

> Словарь статусов как в `ROADMAP.md`: done / in progress / not started / open / partial / pending verification. Галочка `[x]` ставится только при наличии кода, автоматической проверки и записанного run ID.

**Статус GROUND на 2026-12-08 (G1 закрыта; product version 3.1.2).** G0-01 выполнен в 2.0.46; G0-02, G0-03, G0-06 и G0-08 — в 2.0.47; G0-07 и G0-09–G0-11 реализованы в 2.0.48; Biome fixture corrections выпущены в 2.0.49–2.0.53; nested probe работает внутри реального checkout; 2.0.54 исправляет генерацию исходных файлов; 2.0.55 ограничивает временный Knip project только nested fixture; 2.0.56 переносит в него intentional Knip ignores; 2.0.57 восстанавливает mental_simulation API; 2.0.58 добавляет controlled-execution CLI gates и Docker acceptance для benchmark/validate; 2.0.59 подключает gate helpers в CLI; 2.0.60 нормализует TypeScript-форматирование и синхронизирует Biome schema. 2.0.61 исправляет CLI acceptance harness: benchmark/validate проходят только с явным CONTROLLED_EXECUTION, allowlist и временным корнем. G0 закрыта на SHA `577c219edb22b38d487f15f60cb55ebf2b0a3c49`: Aether CI 47971783788, Capabilities 47971783810, Structure 47971784010 и Supply chain 47971783822 — все четыре зелёные. G0-04 подтверждена реальными benchmark/validate в Docker; G0-05: две серии по 10/10 успешных прогонов, CV 8,55 % и 3,02 %, объединённый CV 6,46 % (high-load flag=true в обоих запусках; калибровка отдельных метрик остаётся задачей G4). Nested-fixture/tooling probe зелёный. G0-01…G0-12 закрыты; G1-01 (идемпотентная миграция SQLite ledger schema) реализована в 2.0.63 и проверена; G1-02 (Pydantic Observation/Evidence/Profile contracts) реализована и проверена в 2.0.64; G1-03 (fixed allowlisted profile registry) реализована в 2.0.65; G1-04 реализована и проверена на SHA `64024be30a77bc9c5ceb659a807ccdb7cf036f5c` (Aether CI 47985186944, Capabilities 47985187116, Structure 47985186935, Supply chain 47985187012; workflow dispatch probe 47985358650); G1-05 реализована и проверена на SHA `83084b369ecf88e55057dc021cd1c76c7d52a7fd` (Aether CI 47986031919, Capabilities 47986031953, Structure 47986031894, Supply chain 47986031983; workflow dispatch probe 47986201817); G1-06 CLI (measure/ledger) реализована и проверена на SHA `26043fc90a28340b7d70f3c9d1ebca1979a52514` (Aether CI 47987275668, Capabilities 47987275617, Structure 47987275637, Supply chain 47987275591; workflow dispatch probe 47987457973). Первичный сбой из-за отсутствующего импорта `json` исправлен в 2.0.74. G1-07 corpus v0 добавлена в 2.0.76; первичный Aether CI прошёл 173 теста, но format gate выявил четыре TypeScript fixture-файла. 2.0.77 форматировала их в два пробела, но canonical TypeScript printer использует четыре; 2.0.78 применяла четыре пробела, но три файла всё ещё отличались quote style; TypeScript printer использует одинарные кавычки. 2.0.79 применяла single quotes и четыре пробела, но printer также удаляет пустые строки между top-level statements. 2.0.80 удаляет эти строки и обновляет digest. Exact-SHA verification pending. G1-08 реализована в 2.0.81: raw Reverse CLI output помещается в явный `<untrusted_data>` блок; вне блока передаются только enum `status` и числовой `exit_code`. Injection regression test добавлен. G1-09 реализована в 2.0.82: добавлена owner-команда `/ledger`, использующая bounded read-only ledger report; CLI и чат используют единый контракт. G1-10 реализована в 2.0.83: конфигурация `grounding.enabled: true` допускается только с `mode: shadow`; отсутствующая секция в legacy settings возвращает disabled. G1-11 реализована в 2.0.84: sleep workflow запускает `health`, `source_inventory` для `tests/aether/corpus` и вложенного `mini-project`, а сводка записывается в GitHub Actions job summary. Добавлен обязательный acceptance gate: все три JSON-ответа должны содержать `status=completed` и `observation.id`; иначе sleep job красный. G1-11 принята: sleep dispatch 48019937221 и Aether CI 48019704508 прошли на SHA `09e255fae8a04c086ae043522eba4dc962d81ab4`; Capabilities 48019704437, Structure 48019704400 и Supply chain 48019704471 также зелёные. Read-only ledger после persistence подтвердил три записи для этого SHA (`obs_742dd051eaa942e29fb2807073a4d75a`, `obs_dbcc9e5d4f6d4546aa37eebd40cefd97`, `obs_bbbe26d8a08d45b79dd4332356edee62`) с `host_class=gh-linux-x64-ubuntu26-20261129.15.1`. `grounding.enabled=true` только в shadow; `evolution_enabled=false`. G1-12 закрыта в 2.1.0; G2-01 и G2-02 закрыты; следующий этап — G2-03.

**Delivery checkpoint — 2026-12-08 (code SHA `174b0dd577bd4bccae1fbfe818a7f1432529a1c0`; state commit `36d67ea4844f78c02c92d1185ea7c887e117eff1`).** Structural indexing is now provenance-backed: `indexer@2` attaches E1 to structural nodes and hyperedges, rotates evidence on content changes, and is a no-op on an unchanged second pass. `repo_inspector.inspect_repository` delegates to the indexer while retaining the external-root compatibility path. The nightly sleep cycle indexes the real graph, evaluates it in shadow mode without writing proposed confidence back, checks I-1…I-7, compares confidence deltas and publishes a summary. Successful nightly run **48087436701** recorded 162/162 structural nodes with E1, 390 E1-backed edges, zero invariant findings, zero confidence discrepancies >0.2, and 5/5 scheduled read-only observations. The initial report was push-triggered and does not count as a scheduled soak night. G3-06 now requires three consecutive scheduled-night reports spanning at least 48 hours, with complete E1 coverage, zero invariant findings and zero unexplained confidence discrepancies; the seven-day long-term monitor continues in the background and no longer blocks this limited transition. The owner is notified before any shadow→active change.

The G4 pipeline now records M-01 build time inside the fixed Docker sandbox, M-02 test-suite time on the CI runner, M-03 benchmark, M-07 golden validation, and nightly M-04/M-05/M-06/M-08 read-only profile samples. Baselines are host- and code-fingerprint-scoped and calibrate only after each metric's registered minimum; quality-gate output is currently `insufficient_data`, as expected for the first run. Successful measurement run **48087436811** persisted the ledger; seeded 20+20 regression is wired for a tagged/manual run but is not yet accepted. G3/G4 phases remain **in progress**; source evolution remains disabled.

**G4 seeded positive-control — 2026-12-08.** Real runner workflow **48088689459** (commit `05480dd9a57d014851efe990018f81afc4ebe3b0`, artifact **16180466575**) executed 20 interleaved baseline + 20 candidate repetitions. M-03 baseline median **23.93 ms** (CV **3.74%**); candidate median **31.65 ms** (CV **5.06%**), a **32.3% increase**. The detector returned `regression`, `noisy=false`; the +25% seeded scenario was detected. The quality gate correctly remains `insufficient_data` for M-01…M-08 because multi-run baselines are not calibrated yet; `evolution_blocking=true`. The positive-control criterion is met; false-positive-rate validation and the seven-run baselines remain open.

---

## 1. Как идёт поставка

### 1.1. Особенности процесса (учтены в планировании)

- Владелец не копирует и не загружает файлы в репозиторий. Изменения вносят ИИ-ассистенты напрямую в `main` через коннекторы/плагины GitHub: без новых веток, pull request, ZIP-архивов и дополнительных подтверждений; ссылка `main` обновляется только перемоткой (fast-forward) от ожидаемого SHA, force-push запрещён (`AGENTS.md` §3). Описания прежнего процесса (`AGENTS.md` §3.0, `docs/GITHUB.md`, README: веб-интерфейс на планшете, загрузка файлов, ZIP-фолбэк, PR-проверки) устарели и обновляются в G0-09.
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
9. Все изменения фазы вносятся прямыми мелкими коммитами в `main` (fast-forward от ожидаемого SHA, без веток, PR, ZIP и force-push); после каждого коммита `main` остаётся рабочим.
10. Новые механизмы по умолчанию выключены или в режиме «тень»; миграции и форматы обратно совместимы.
11. Если проверка после пуша красная, следующий коммит исправляет вперёд или откатывает revert-коммитом; фаза не закрывается, пока итоговый SHA не получил зелёные запуски.

### 1.3. Принцип «флаг → тень → боевой режим»

Каждый новый механизм сначала пишет данные «в тени» (не влияя на поведение пульса и чата), затем отображается владельцу, и только после накопления данных начинает влиять на кодлеты, драйвы и Critic. Это позволяет откатить влияние флагом `grounding.*` без потери накопленных данных. В модели прямой поставки без предмерджевой проверки принцип обязателен: код может попасть в `main` до того, как кто-то проверил его поведение, поэтому поведенческое изменение всегда отделено от вливания кода и включается отдельным коммитом по объективным критериям (G3-06, G5-07).

### 1.4. Вложенные каталоги разрешены

Любая вложенность допустима (`src/`, `tests/`, `aether/`, корпус). Прежние ограничения — плоский `src/` (`AGENTS.md` §2) и правила `tests/check-structure.mjs` (глубина, импорты «не покидают плоский `src/`») — снимаются в G0, **до** появления первого вложенного файла. Порядок: (1) обратно совместимое обновление инструментов и зелёные проверки на плоской раскладке; (2) тест-фикстуры вложенной структуры; (3) только затем вложенные файлы в продукте. Перенос существующих файлов в подкаталоги этим этапом не планируется.

---

## 2. Обзор фаз

| Фаза | Название | Версия | Зависит от | Оценка (рабочих сессий с ассистентом / календарно) | Главный результат | Откат |
|---|---|---|---|---|---|---|
| **G0** | Разведка, контракты, процесс и вложенность | 2.0.46 | — | 5–7 / ≈ 1.5–2 нед. | Golden-образцы вывода Reverse, ADR, актуальные правила процесса, инструменты готовы к вложенным каталогам | Изменения обратно совместимы; откат revert-коммитом |
| **G1** | Мост измерений и леджер | 2.1.0 | G0 | 6–8 / ≈ 2 нед. | Профили, `Observation`, таблицы леджера, `--mode measure`, `/ledger`, nightly shadow evidence | **done**; `grounding.enabled=true` только с `mode=shadow`; evolution выключена |
| **G2** | Структурный индексатор и граф v2 | 2.1.1 | G1 | 6–8 / ≈ 2 нед. | Граф с реальными узлами/рёбрами, E1-доказательства, `content_hash` | Миграция v2→v1 не нужна: граф перестраивается индексатором; файл v1 сохраняется копией |
| **G3** | Движок доказательств и противоречий | 2.1.2 | G2 | 5–6 / ≈ 1.5 нед. | Уверенность по классам, потолок E0, устаревание, противоречия, `coherence` | Флаг `grounding.engine=shadow` — расчёт без записи в граф |
| **G4** | Измерение производительности и корректности | 2.2.0 | G1, G2 | 8–10 / ≈ 3 нед. | Корпус, реестр метрик, базы, чередуемые прогоны, детектор регрессий, `aether_measure.yml` | Отключение workflow; данные остаются в леджере |
| **G5** | Планировщик, реальные кодлеты, драйвы и мотивационные сигналы | 2.2.1 | G3, G4 | 5–6 / ≈ 2 нед. (оценка уточняется) | Приоритизация измерений; типизированные Knowledge Gap, Information Gain, Prediction Error, Novelty, Actionability и Growth proxy; shadow Research Goals; реальные драйвы | `grounding.codelets=legacy`; мотивация остаётся shadow |
| **G6** | Critic v2 и интерфейс владельца | 2.3.0 | G3, G4, G5 | 5–6 / ≈ 2 нед. | Critic по графу и базам, `/measure`, `/coverage`, расширенный `/graph`, отчёты | `grounding.critic=legacy` |
| **G7** | Стабилизация (soak) и приёмка этапа | 2.3.x | G6 | 3–4 / ≥ 2 нед. (минимум 14 ночей) | KPI K-1…K-11 достигнуты, отчёт о границах, решение go/no-go | Остановка расписаний; состояние сохраняется |


**Утверждённая интеграция внутренней мотивации (R&A 3.0, 2026-12-08).** Подробная спецификация: [AETHER_MOTIVATION.md](AETHER_MOTIVATION.md). Это расширение существующих фаз G5–G7, а не новая дорожка. G5-01 (планировщик измерений) остаётся отдельной задачей; предлагаемые следующие элементы:
- **G5-10:** типизированные сигналы Knowledge Gap, Information Gain, Prediction Error, Novelty, Goal Relevance, Actionability, Resource Cost и Evidence Quality; все сигналы shadow-only.
- **G5-11:** предрегистрация прогнозов до измерений и noise-aware Prediction Error; surprise не является доказательством или самостоятельной наградой.
- **G5-12:** иерархия Owner/System/Development/Research Goals и генерация Research Goal предложений без права на самовольное исполнение.
- **G6-09:** структурированная Reflexion после существенных действий/неудач; уроки сохраняются как проверяемые гипотезы, не как автоматически истинные факты.
- **G7-09:** soak мотивационного контура: калибровка, повторяемость, novelty decay, no-action, соблюдение бюджетов, отсутствие циклов и обходов Critic.
Все пункты выше — утверждённый план, не заявление о реализации. Архитектурная граница дополнительно зафиксирована в `docs/AETHER_ARCHITECTURE.md` и `docs/AETHER_EVOLUTION.md`. Переключение в active требует отдельных критериев, тестов и решения владельца; никакое изменение не разрешает source evolution.

Итого при комфортном темпе: **≈ 16–19 недель календарно**, ≈ 43–55 рабочих сессий. Оценка зависит от цикла «коммит в `main` → запуск Actions → разбор сбоя», а не от объёма кода; закладывайте 20–30 % запаса на фазы G4 (шум раннеров) и G7 (ожидание 14 ночей).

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
| G1-11 [x] | Ночной shadow collection: health + corpus + nested mini-project; persist-before-gate и read-only ledger acceptance | `.github/workflows/` 🔒 | sleep 48019937221 success; 3 persisted observations; exact-SHA CI green |
| G1-12 [x] | Документация и синхронизация версий 2.1.0; owner-authorized T2-07 rollback parity pull-forward | docs, scripts, tests | чеклист §1.2 + parity tests + real rollback run 48019109786 |

**Выход фазы.**
- [x] GR-01, GR-02, GR-17 (частично), GR-19 — закрыты.
- [x] Ночной запуск пишет ≥ 3 наблюдения; `/ledger` их показывает.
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
| G2-03 [x] | `structural_indexer.py`: рекурсивный обход `src/**/*.ts`, хеши, импорты (`./`, `../`, `index.ts`), экспорты, регистрации MCP/CLI, связи с тестами; узлы по полному пути; метод версионируется (`indexer@2`) | `aether/skills/` | golden на корпусе и на срезе `src/`; вложенная фикстура (одноимённые файлы, симлинк-цикл) |
| G2-04 [x] | Каждый структурный факт → E1 с `input_hash`; E1 обновляется при смене content hash, неизменённый проход — no-op | `aether/skills/structural_indexer.py` | `test_structural_e1.py`; Aether CI 48087436775 |
| G2-05 [x] | `repo_inspector.inspect_repository` делегирует индексатору; поля `indexed/total/coverage` и внешний source-root API сохранены | `aether/skills/repo_inspector.py` | Aether CI 48087436775 |
| G2-06 | `--mode index [--full]` и `/graph` с отображением `confidence/origin/evidence` | `main.py`, comms 🔒 | контрактные тесты |
| G2-07 [x] | Инварианты I-1…I-7 проверяются тестами и в nightly shadow report на реальном графе | `aether/core/evidence.py`, sleep workflow | Aether sleep 48087436701: 0 findings |
| G2-08 [x] | Ночной цикл обновляет структурный граф до консолидации и публикует отчёт | `.github/workflows/aether_sleep.yml` | Aether sleep 48087436701 success |
| G2-09 | Документация, версия 2.1.1 | docs | чеклист §1.2 |

**Выход фазы.**
- [ ] K-1: 100 % `src/**/*.ts` (на любой глубине) — узлы с E1-доказательством.
- [ ] I-1…I-7 выполняются на реальном графе (запуск Actions).
- [ ] Повторный `index` без изменений даёт нулевой diff (K-5, структурная часть).
- [ ] `reverse_mastery` в этой фазе остаётся 0 по новому определению (нет поведенческих доказательств) — это ожидаемо и фиксируется в отчёте, чтобы не имитировать прогресс.

**Ограничения (запись в CAPABILITIES).** Разбор текстовый; динамические импорты и реэкспорты могут быть не учтены; уверенность E1 ограничена 0.8.

---

## 6. G3 — Движок доказательств и противоречий (2.1.2)

**Цель.** Уверенность в графе вычисляется из доказательств по §4 спецификации и защищена от «накачки» моделью.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G3-01 | 🔒 `aether/core/evidence.py`: классы E0–E4, формула `1 − Π(1 − w·q)`, дедупликация `(method, input_hash)`, `q_fresh`, `q_age` | core | табличные тесты формулы, граничные случаи |
| G3-02 | 🔒 Потолок 0.30 для рёбер только с E0; добавление гипотез LLM только как `origin=hypothesis` | core, `memory.py`/`loop.py` | тест GR-06 |
| G3-03 | 🔒 Устаревание: смена `content_hash` → `status=stale`, постановка в `measure_queue` | core | тест GR-07 |
| G3-04 | 🔒 Противоречия: запись, снижение `coherence`, приоритет 1.0, ручное закрытие через `/ledger` | core, comms | тест GR-08 |
| G3-05 [x] | Shadow-оценка без записи в граф; сравнение прежней/предлагаемой уверенности и отчёт дельт | `aether/core/sleep_engine.py` | Aether sleep 48087436701: 0 delta >0.2 |
| G3-06 | Переключение `grounding.engine`: `shadow` → `active` после 3 последовательных scheduled-night отчётов за ≥ 48 часов; 7/7 независимых ускоренных проверок; 100% E1 для структурных узлов; 0 нарушений I-1…I-7 и 0 расхождений confidence > 0.2. Семидневный мониторинг продолжается в фоне и не блокирует этот ограниченный переход. Отдельный коммит, журнал и уведомление владельца; возврат флага в `shadow` обязателен и проверяем | config 🔒 | новый soak-report gate |
| G3-07 | Исключить гипотезы из `spreading_activation` по умолчанию (I-3) | `hypergraph.py` 🔒 | property-тест |
| G3-08 | Документация, версия 2.1.2 | docs | чеклист §1.2 |

**Выход фазы.**
- [ ] GR-05, GR-06, GR-07, GR-08 закрыты.
- [ ] K-4 достигнут: нет рёбер `confidence > 0.5` без доказательства ≥ E1.
- [ ] Тест «модель не может поднять уверенность выше 0.30 без внешнего доказательства» зелёный.
- [ ] Критерии G3-06 выполнены, режим переведён в `active` отдельным коммитом, переключение записано в журнале.

---

## 7. G4 — Измерение производительности и корректности (2.2.0)

**Цель.** Появляется внешний, независимый от эволюции набор проверок: корректность на golden и производительность с шумовыми порогами.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G4-01 | Корпус v1: `bench/` (CPU-, I/O-, startup-сценарии), `expected/` (golden для `validate`) | `tests/aether/corpus/` 🔒 | детерминизм |
| G4-02 | 🔒 `aether/config/metrics.yaml`: M-01…M-08, шумовые пороги, число прогонов, CV | config | валидация схемы |
| G4-03 | `bench_cli`, `validate_golden` и M-01 `ci_build` выполняются в фиксированной Docker-песочнице; M-02 `ci_test` — фиксированный CI test-suite runner | `aether/bridge/` | реальные CI наблюдения; профильный набор ещё требует полной приёмки |
| G4-04 [x] | Медиана/MAD/ДИ, CV, host/code-fingerprint-scoped `baselines`, статус `noisy`; baseline `min_runs=21` для M-04/M-06, `control_min_runs=10` только для same-code negative control; live candidate comparison остаётся 21/arm | bridge/core 🔒 | G4 run 48138960773: 8/8 baselines calibrated; M-04/M-06 n=21; CV thresholds unchanged |
| G4-05 | Детектор регрессий; E3 M-03 только после 7 повторов на том же host/code fingerprint | core 🔒 | seeded 20+20 control in 48138960773 detected regression; E3 persistence/provenance check remains open |
| G4-06 [x] | 🔒 `aether_measure.yml`: ежедневное расписание + `workflow_dispatch`, Docker sandbox, артефакты 30 дней, ledger persistence и общий concurrency lock | workflows | measurement run 48087436811 success |
| G4-07 [x] | Серия повторных zero-change запусков; CV/noise calibration по каждому metric/host; пороги не ослаблять без отчёта | config 🔒 | G4 run 48138960773: 20 real no-change observations split 10+10; same-code gate passed |
| G4-08 [x] | Seeded regression: 20 interleaved baseline + 20 candidate; +25% workload detected on real runner | workflows | Run 48088689459: +32.3%, CV 3.74%/5.06%, `regression`, not noisy |
| G4-09 [x] | Гейт качества вычисляется и выводится; на первой серии корректно сообщает `insufficient_data` | core 🔒 | measurement run 48087436811 |
| G4-10 | Ретенция и сводки (GR-16) | storage 🔒 | тест свёртки |
| G4-11 | Документация, версия 2.2.0 | docs | чеклист §1.2 |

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
| G5-01 | 🔒 `aether/core/planner.py`: приоритет по §8.2, бюджет запуска, детерминированные тай-брейки, запись `planned_json` | core | GR-11 |
| G5-02 | 🔒 `NoveltyScorer` (Jaccard по последним 20 эпизодам) | `attention.py` | юнит-тесты |
| G5-03 | 🔒 `ReverseAnomalyCodelet` на данных леджера (регрессии, противоречия, серии отказов) | attention | тест на синтетическом леджере |
| G5-04 | 🔒 `CuriosityCodelet`/`HomeostasisCodelet` по очереди и границам драйвов | attention | юнит-тесты |
| G5-05 | 🔒 Реальные драйвы: `reverse_mastery`, `allowlist_mastery`, `coherence`, `efficiency`, `curiosity` | `homeostasis.py` | совпадение с ручным подсчётом на фикстуре (GR-12) |
| G5-06 | Режим `grounding.codelets=shadow`: считаем и логируем рядом со старыми, но выбор внимания остаётся прежним; отчёт различий за 3 последовательные scheduled-night отчёта и ≥ 7 независимых детерминированных сравнений, spanning ≥ 48 часов. Семидневный мониторинг продолжается в фоне | core | сравнительный отчёт |
| G5-07 | Переключение в `active` после 3 последовательных scheduled-night отчётов за ≥ 48 часов и ≥ 7 независимых сравнений: 0 падений конвейера, пульс ≤ +5 с, сообщение владельца всегда выигрывает. Семидневный мониторинг продолжается в фоне. Отдельный коммит, журнал, `legacy` для отката и уведомление владельца | config 🔒 | — |
| G5-08 | Ночной запуск: `measure --plan` в рамках бюджета 20 мин | workflows 🔒 | замер времени |
| G5-09 | Документация, версия 2.2.1 | docs | чеклист §1.2 |
| G5-10 | 🔒 Типизированные мотивационные сигналы: Knowledge Gap, Information Gain, Prediction Error, Novelty, Goal Relevance, Actionability, Resource Cost, Risk и Evidence Quality; сохранить `allowlist_mastery` как отдельную операционную компетенцию; детерминированная нормализация и provenance | core/attention/homeostasis | тесты на фикстурах; шумные/устаревшие/неподтверждённые входы не влияют на score |
| G5-11 | Предрегистрация прогноза до измерения; noise-aware Prediction Error и novelty decay; сигнал удивления не является доказательством или самостоятельной наградой | bridge/ledger | тесты прогноза, шума, повторов и воспроизводимости |
| G5-12 | Иерархия Owner/System/Development/Research Goals; Research Goal создаётся как предложение с основанием, ожидаемой ценностью, бюджетом и условием остановки | planner/memory | тесты приоритета целей, no-action и отсутствия самовольного исполнения |

**Выход фазы.**
- [ ] GR-11, GR-12 закрыты.
- [ ] K-2 ≥ 0.40 промежуточно (итоговый порог 0.60 — на G7); K-3 растёт по неделям.
- [ ] Пульс не медленнее более чем на 5 с; ночной план ≤ 20 мин (K-8).
- [ ] Критерии G5-07 выполнены, переключение записано в журнале.

---

## 9. G6 — Critic v2 и интерфейс владельца (2.3.0)

**Цель.** Решения Critic опираются на граф и базы; владелец видит, что именно измерено и насколько этому можно верить.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G6-01 [x] | 🔒 Critic v2: условие `no_baseline`, риск по графу, структурное сопоставление с рефлексиями, логирование компонентов оценки, ссылки на доказательства | `critic.py` | Aether CI 48138960868 (164 tests); Capabilities 48138960711; Structure 48138960740; Supply chain 48138960628 |
| G6-02 [x] | 🔒 Требование: `expected_effect` ссылается на метрику реестра (изменение схемы/промпта `experiment.py`) | experiment/schemas | Aether CI 48138960868 (164 tests); Capabilities 48138960711; Structure 48138960740; Supply chain 48138960628 |
| G6-03 | `/measure` (read-only, ≤ 5 наблюдений, ≤ 60 с, лимит частоты) | comms 🔒 | контрактный тест |
| G6-04 | `/coverage`, расширенный `/graph`; три категории ответов: измерено / выведено / гипотеза | comms 🔒, main | GR-14 |
| G6-05 | Отчёт в PWA: компактная карточка «покрытие и доверие» (без токенов и секретов); данные из ответа Worker/Actions | `aether-ui/` | `node --check`, ручной просмотр |
| G6-06 | Ночной отчёт: что измерено, что устарело, открытые противоречия, топ-5 «слепых» модулей | sleep/comms | снимок отчёта |
| G6-07 | Гейт §7.2 показывается в отчётах (не блокирует) | core | три исхода |
| G6-08 | Документация, версия 2.3.0 | docs | чеклист §1.2 |
| G6-09 | Структурированная Reflexion: прогноз → результат → причина с неопределённостью → урок → область применимости; Critic проверяет релевантность и противоречия урока | memory/critic/sleep | тесты на неудачах, ложных выводах и повторном применении урока |

**Выход фазы.**
- [ ] GR-13, GR-14, GR-18, GR-19 закрыты.
- [ ] Любая гипотеза без свежей базы отклоняется (K-11 = 100 % на тестовом наборе).
- [ ] Владелец прошёл сценарии: `/measure`, `/coverage`, `/ledger`, `/graph` в приватном чате и в Issues, результат записан.

---

## 10. G7 — Стабилизация и приёмка этапа (2.3.x)

**Цель.** Доказать устойчивость на времени и принять решение, пригоден ли набор метрик как основа для эволюции.

| ID | Задача | Результат |
|---|---|---|
| G7-01 | Soak: ≥ 14 ночей подряд без непонятных сбоев; все сбои зафиксированы в леджере и объяснены | K-10 |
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
| **M4 «Есть линейка»** | G4 | Недельный запуск даёт метрики корректности и производительности с базами и шумом |
| **M5 «Aether сам выбирает, что мерить»** | G5 | Ночной план измерений собирается планировщиком; драйвы отражают реальность |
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
| Красный `main` после прямого коммита | Fix-forward или revert-коммитом в рамках текущей сессии; новые изменения поверх красного `main` не вносятся (RK-9) |
| Инструмент репозитория не принимает вложенность | Не создавать вложенные файлы в продукте до исправления инструмента; обратно совместимая правка (G0-10) или запись ограничения в ADR (RK-11) |

---

## 13. Календарный план (ориентир; неделя = 5 рабочих дней)

| Нед. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17–19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G0 | ■ | ■(½) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| G1 |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| G2 |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |
| G3 |  |  |  |  |  |  | ■ | ■(½) |  |  |  |  |  |  |  |  |  |
| G4 |  |  |  |  |  |  |  | ■(½) | ■ | ■ | ■ |  |  |  |  |  |  |
| G5 |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |  |  |  |
| G6 |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |  |
| G7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■■ |

Параллельное ведение G3 и G4 сокращает общий срок примерно на 1.5–2 недели при наличии ресурсов; по умолчанию план линейный.

---

## 14. Реестр рисков по фазам (кратко; полный перечень — RK-1…RK-12 в спецификации)

| Фаза | Главный риск | Ранний сигнал | Ответ |
|---|---|---|---|
| G0 | Расхождение сигнатур с предположениями (RK-7) | Ошибка парсинга образцов | Исключить/переопределить профиль |
| G1 | Выход за пределы корня при нормализации путей | Негативные тесты красные | Блокирующий дефект, фикс до слияния |
| G2 | Индексатор пропускает конструкции (RK-3) | Расхождение golden после правок `src/` | Добавить `limitations`, расширить шаблоны, не повышать вес E1 |
| G3 | Двойной учёт одного доказательства | Property-тест дедупликации красный | Исправить ключ дедупликации |
| G4 | Шум раннера (RK-1) | CV > 10 % после калибровки | Перевод в информационные, опора на корректность |
| G4 | Песочница не запускает сценарии корпуса (Q-3) | Нет вывода `benchmark` в песочнице | Запасной вариант: внешний таймер сценариев |
| G5 | Драйверы «пляшут» из-за малых выборок | Скачки `efficiency` >0.3 за сутки | Сглаживание, минимальные окна |
| G6 | Critic отклоняет всё (слишком строгие условия) | 100 % `no_baseline` при свежих базах | Проверить срок свежести (14 дней) и привязку метрик |
| G7 | Нестабильность ночных запусков | Падения по таймаутам/правам | Разбор через `AI-DEBUG-SUMMARY`, исправление, перезапуск счётчика 14 ночей |
| G0 | Инструменты ломаются на вложенности (RK-11) | Красные `structure`/сборка после правки | Обратно совместимое обновление, revert-коммит, повтор на временной фикстуре |
| Все | Красный `main` после прямого коммита (RK-9) | Красные Actions на итоговом SHA | Fix-forward или revert, не накапливать коммиты поверх красного `main` |

---

## 15. Журнал фаз (шаблон для заполнения)

Для каждой фазы заводится запись в `docs/ROADMAP.md` (блок *Status at a glance*) и в этот журнал:

```
### Gn — <название> — версия <x.y.z>
Статус: not started | in progress | partial | pending verification | done
Коммиты: <sha7>, <sha7>
Запуски: Aether CI <run>; Capabilities <run>; Structure <run>; Supply chain <run>; <другие>
Закрытые требования: GR-..
Отклонения от плана: ...
Известные ограничения (внесены в CAPABILITIES): ...
Решения владельца: ...
Итоговый SHA и дата приёмки: ...
```

---


### G0 — Разведка, контракты, процесс и вложенность — версия 2.0.62
Статус: done
Коммиты: `9080da1`, `7711833`, `aeb8cbb`, `6dcfabc`, `308a57f`, `577c219`
Запуски: Aether CI 47971783788; Capabilities 47971783810; Structure 47971784010; Supply chain 47971783822; повторный Aether CI для G0-05 47971220087; G0 CLI probe 47907750608
Закрытые требования: G0-01…G0-12; GR-02, GR-20, GR-21, GR-22; Q-1, Q-2, Q-3, Q-7, Q-8
Отклонения от плана: hotspots исключён из G1 allowlist (Reverse требует CONTROLLED_EXECUTION для host process profiling); fixtures исключён как generic caller-authored command runner. Reverse evidence доступен через MCP, но не через CLI.
Известные ограничения: runner high-load flag=true в двух zero-run сериях; CV остаётся ниже 10 %, но G4 обязан откалибровать шум отдельно для каждой метрики. Grounding runtime и evolution не включены.
Решения владельца: Gemini candidate запрещён до завершения G4; `evolution_enabled` остаётся `false`.
Итоговый SHA и дата приёмки: `577c219edb22b38d487f15f60cb55ebf2b0a3c49`, 2026-12-08.

### G1 — Мост измерений и леджер — версия 2.0.70 (инкремент G1-04)
Статус: in progress
Коммиты: `339f097`, `c9ebca9`, `64024be`
Запуски: Aether CI 47985186944; Capabilities 47985187116; Structure 47985186935; Supply chain 47985187012; Aether workflow dispatch probe 47985358650 — все success на SHA `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`.
Закрытые задачи: G1-01…G1-04. G1-04 добавляет фиксированный read-only runner, path confinement (включая симлинки и `..`), bounded process tree/output/timeout, profile JSON validation, SHA-256 payload/target digest и SQLite Observation persistence.
Отклонения от плана: controlled-exec профили намеренно возвращают unavailable до G4 Docker measurement runner; произвольные аргументы отклоняются. Raw Reverse output не сохраняется; в леджере остаются дайджест, числовая/enum сводка и относительные пути.
Известные ограничения: сбор профилей ещё не подключён к CLI, pulse или sleep; G1-05…G1-12 открыты. Профили benchmark/validate не запускаются этим мостом до G4.
Решения владельца: владелец разрешил Gemini в рамках плана и будущий запуск эволюции после всех ворот; до G4 Gemini-кандидаты не генерировать, `evolution_enabled: false`.
Итоговый SHA и дата проверки инкремента: `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`, 2026-12-08.

### G1 — Мост измерений и леджер — версия 2.0.72 (инкремент G1-05)
Статус: in progress
Коммиты: `83084b3`
Запуски: Aether CI 47986031919; Capabilities 47986031953; Structure 47986031894; Supply chain 47986031983; Aether workflow dispatch probe 47986201817 — все success на SHA `83084b369ecf88e55057dc021cd1c76c7d52a7fd`.
Закрытая задача: G1-05. Сохранён legacy `reverse_adapter.run_reverse` и его узкий allowlist; все восемь measurement profiles остаются отдельным реестром; default response shape, argv и timeout закреплены тестами; `optimize` отклоняется.
Отклонения от плана: нет. Legacy adapter намеренно не расширен до произвольных CLI-команд; измерительный bridge вызывается отдельно.
Известные ограничения: G1-06…G1-12 открыты; controlled-exec profiles остаются недоступны до G4.
Решения владельца: Gemini разрешён по плану; evolution остаётся выключенной до прохождения всех GROUND/TRACE ворот.
Итоговый SHA и дата проверки инкремента: `83084b369ecf88e55057dc021cd1c76c7d52a7fd`, 2026-12-08.

### G1 — Мост измерений и леджер — версия 2.0.75 (инкремент G1-06)
Статус: in progress
Коммиты: `9967aa6` (первичная реализация, Aether CI: 99 passed / 1 failed), `26043fc` (fix-forward).
Запуски fix-forward SHA `26043fc90a28340b7d70f3c9d1ebca1979a52514`: Aether CI 47987275668; Capabilities 47987275617; Structure 47987275637; Supply chain 47987275591; Aether workflow dispatch probe 47987457973 — все success.
Закрытая задача: G1-06. CLI `--mode measure --profile` вызывает только фиксированный профиль; `--dry-run` показывает профиль и не исполняет Reverse; `--mode ledger --limit N` читает ограниченную сводку через SQLite `mode=ro` без миграции/записи и без raw output.
Исправление: первичный CI выявил отсутствующий `import json` в read-only ledger decoder; добавлен импорт и проверки декодированных полей. Проверки не ослаблялись.
Ограничения: G1-07…G1-12 открыты; `--plan` и controlled-exec остаются вне G1-06.
Решения владельца: Gemini разрешён в рамках плана; production evolution остаётся выключенной до всех GROUND/TRACE ворот.
Итоговый SHA и дата проверки инкремента: `26043fc90a28340b7d70f3c9d1ebca1979a52514`, 2026-12-08.

### 15.3. G1-11 nightly acceptance — 2.0.92

- Exact source SHA: `09e255fae8a04c086ae043522eba4dc962d81ab4`.
- Aether CI `48019704508`, Capabilities `48019704437`, Structure `48019704400`, Supply chain `48019704471` — all success.
- Sleep dispatch `48019937221` — success; post-persistence read-only ledger confirmed three completed observations for this SHA: health `obs_742dd051eaa942e29fb2807073a4d75a`, corpus `obs_dbcc9e5d4f6d4546aa37eebd40cefd97`, nested mini-project `obs_bbbe26d8a08d45b79dd4332356edee62`.
- Runner class: `gh-linux-x64-ubuntu26-20261129.15.1`. Persistence commit `db65f5bc47b38f5c42dd14b786c08ccf85fab3a0` changed only `aether/memory/memory.db`; knowledge graph remained at 93 nodes / 0 hyperedges.

### 15.4. G1-12 and T2-07 pull-forward — 2.1.0

- T2-07 owner authorization recorded 2026-12-08. Shared settings-backed allowlist, segment-aware `**` matcher, Critic/shell parity corpus and nested positive/negative rollback tests are delivered.
- Parity exact SHA `cb11d1a9381036a9622d71f29a86ff6e016aa28e`: Aether CI `48015846020`, Capabilities `48015846023`, Structure `48015845905`, Supply chain `48015846084` — all success.
- Real workflow-run rollback in `reverse-evolution-test`: candidate `64cc1ade59a49625dc5cd57e2e07580e48e5cbc9`; rollback run `48019109786` success; revert `4ddffbfdcd02a15bb35c47ab84893c7c51d5c8c8` on remote main.
- README, AGENTS §5, D-07, Architecture, Capabilities, TRACE decisions, audit and execution checkpoint synchronized. G1 exit criteria met; production evolution remains disabled.

## 16. После этапа (не входит в GROUND, только направления)

1. **Подключение гейта к эволюции.** Гейт §7.2 как обязательное условие кандидата; затем провальный дрил отката и первый пробный кандидат (остаток R-21). Решение — отдельное, на основании отчёта G7.
2. **Измерение целей владельца.** Явная команда `/measure <path>` с подтверждением цели запуска (не поставки кода) и песочницей для внешних бинарников и проектов (в рамках Reverse legacy-треков и политики из `SECURITY.md`).
3. **Углубление графа.** Узлы функций для самых «горячих» модулей, связи по данным профилирования.
4. **Рефлексии на данных.** Ночная LLM-рефлексия получает структурные факты (расхождения, регрессии, слепые зоны), а не пересказ эпизодов.
5. **Хранилище.** При превышении лимитов git — вынос леджера в отдельное хранилище с сохранением хеш-цепочки и ссылок на доказательства.

---

## Accelerated G3/G4 diagnostic and measurement correction — 2.0.105 (2026-12-08)

Run **48101695721** прошёл 7/7 независимых G3 shadow-проверок реального графа, нарушений инвариантов — 0. G4 выполнил 14 controlled-suite повторов; seeded M-03 20+20 контроль обнаружил регрессию. Семь метрик откалиброваны, M-04 корректно заблокировал приёмку из-за шума. Причина найдена: длительность включала подготовительные операции и отдельный запуск `node --version`. Теперь таймер охватывает только bounded analyzer subprocess; ежедневный runner 48108610641 записал M-04/M-05/M-06. В ускоренном run 48107263654 все восемь baseline откалиброваны, но same-code контроль выявил ранние выбросы M-04/M-05. Следующий run 48108610623 использует пять прогревов и 21 измерение для M-04/M-05/M-06, а отрицательный контроль сравнивает последние 14 измерений как две группы 7+7. Результат: **passed**; G3 7/7, 162/162 узлов с E1, 390/390 evidence-backed edges, coherence 1.0, ноль нарушений инвариантов; G4 все восемь baseline откалиброваны, все same-code контроли стабильны, seeded M-03 20+20 обнаружил регрессию +30,2% без шума. Календарный soak остаётся отдельным обязательным этапом. M-08 сравнивает нормализованный семантический digest, исключая случайные ID, временные метки и пути артефактов. Порог CV не снижен. Ускоренные проверки не заменяют семидневный календарный soak; `evolution_enabled: false`.

## G3/G4 implementation checkpoint — 2.0.104 (2026-12-08)

Status: **implementation increment delivered; exact-SHA CI acceptance passed**: Exact-SHA acceptance on `5f6b301ab4c032b8c449f9d8bd97f80fd138de72`: Aether CI 48078138704 (143 tests passed; Docker benchmark/validate and isolated candidate sandbox passed), Capabilities 48078138666, Structure 48078138507, Supply chain 48078138613 — all success. G2-04 (E1 attachment and incremental indexing) remains an upstream dependency and is not claimed complete. G3/G4 therefore remain in progress.

### G3 — Evidence & Contradiction Engine

- Implemented `aether/core/evidence.py`: E0–E4 weights, noisy-OR confidence, deduplication by `(method,input_hash)`, quality/coverage/freshness decay, changed-input stale penalty, E0 cap 0.30, deterministic evidence IDs and persistence.
- E1 may be stored without an Observation because deterministic source indexing is not a Reverse measurement. E2–E4 require completed Observations. E3 requires at least three distinct completed Observations on one host, a registered performance metric and CV within that metric's threshold. E4 requires an explicit session identifier; external hash-chain verification remains a separate prerequisite.
- Added stale-node/incident-edge marking and remeasurement queueing; high-confidence edge replacement is refused and contradictions are recorded. Measurement-vs-baseline contradiction helper uses the baseline CI plus three noise bands. Contradictions enqueue affected nodes at priority 1.0; manual resolution requires an explicit owner-authorized call.
- Added shadow graph evaluation and coherence score. The evaluator returns a proposed snapshot and does not write confidence changes to the knowledge graph.
- Hypothesis facts are capped at 0.30 and excluded from spreading activation unless a caller explicitly opts in.
- Added I-1…I-7 graph invariant checker. Referential I-5 checks require the caller to supply the evidence lookup; CI integration is still pending.
- Not complete: indexer-to-E1 attachment, incremental no-op indexing (G2-04), daily shadow reports, seven-day G3-06 evidence and any active-mode transition. Engine remains shadow-only.

### G4 — Measurement & Regression Engine

- Existing deterministic CPU/I/O/startup corpus is retained (G4-01 foundation).
- Added protected `aether/config/metrics.yaml` with M-01…M-08, direction, units, profiles, noise thresholds, minimum sample counts and CV ceilings (G4-02).
- Added `aether/core/metrics.py`: strict registry validation, finite sample validation, median/MAD, robust deterministic 95% median interval, CV, strict A/B interleaving validation, directional regression detection and fail-closed informational quality gate.
- Added provenance-bound metric-sample persistence and per-(metric, SHA, host) baseline upsert/read. E3 evidence admission checks three completed same-host observations and registered metric CV.
- Controlled execution still fails closed outside the existing Docker acceptance boundary. The production `aether_measure.yml` schedule, calibrated zero-run thresholds, 20+20 real-run seeded regression, nightly artifact retention and automatic E3 generation from the runner are not delivered yet.
- The quality gate is informational only and explicitly evolution-blocking; no evolution workflow consumes it.

### Acceptance boundary

- New tests cover formulas, E0 ceiling, freshness/coverage, stale queueing, shadow non-mutation, hypothesis activation exclusion, registry, statistics, interleaving, quality-gate fail-closed behavior and ledger persistence.
- Exact-SHA acceptance on `158ce7661c66e88d2755cfe731121fe97a1e5551`: Aether CI 48075548740 (139 Aether/Reverse tests passed; Docker benchmark/validate and isolated sandbox passed), Capabilities 48075548676, Structure 48075548903, Supply chain 48075548712 — all success. No phase is marked done before all remaining phase criteria pass.
- `grounding.engine=shadow`, `grounding.mode=shadow`, `security.evolution_enabled=false` remain unchanged. No live candidate generation or application is enabled.

---

## 17. История изменений документа

| Версия | Дата | Изменения |
|---|---|---|
| 1.0 | 2026-12-07 | Первая редакция |
| 1.1 | 2026-12-07 | Процесс: владелец не копирует файлы, ассистенты вносят изменения прямыми коммитами в `main` через коннекторы/плагины без веток, PR, ZIP и подтверждений (§1.1, §1.2 п. 9–11, §1.3). Добавлен §1.4: любые вложенные каталоги разрешены. G0 расширена (G0-09…G0-12: правила процесса, инструменты и вложенность; оценка 5–7 сессий). Переключения `shadow` → `active` (G3-06, G5-07) переведены с «решения владельца» на объективные критерии с записью в журнале. K-1 и индексатор — `src/**/*.ts`. Обновлены оценки (≈ 16–19 недель, 43–55 сессий), календарь, условия остановки, риски, шаблон журнала |


### G1 — Мост измерений и леджер — инкремент 2.0.63
Статус: in progress
Коммит G1-01: `bfe01833d37a7abd32ecf6c0d64a048551b52836`
Запуски G1-01: Aether CI 47973212655; Capabilities 47973212707; Structure 47973212800; Supply chain 47973212801 — все зелёные.
Закрытые задачи: G1-01 (schema_version v1; measurement_runs, observations, metric_samples, baselines, evidence, contradictions, measure_queue; legacy rows preserved).
Тесты: migration from legacy database, idempotent repeat, foreign-key rejection.
Следующая задача: G1-03 — fixed allowlisted profile registry.
Ограничения: bridge, profile registry, collection, ledger CLI и sleep integration ещё не реализованы; grounding.enabled=false, evolution remains disabled.


### G1-02 — Контракты Observation, Evidence и Profile — инкремент 2.0.64
Статус: done
Коммит: `01236bb651ddb461f8eb05624c75bb88a52d68b6`
Запуски: Aether CI 47973746039; Capabilities 47973745960; Structure 47973746000; Supply chain 47973745971 — все зелёные.
Изменения: строгие Pydantic-модели v2, диапазоны/форматы hash, status и evidence class enums, bounded args/limits, host metadata.
Тесты: JSON round-trip и отрицательные случаи для duration, repo_sha, quality, evidence class, timeout и mode.
Ограничения: модели не создают записи в ledger автоматически.


### G1-03 — Реестр фиксированных профилей — инкремент 2.0.65
Статус: in progress до exact-SHA Actions
Коммит: ожидает проверки
Профили: health, analyzers, source_inventory, dependencies, binary_header, compare_runs, bench_cli, validate_golden.
Безопасность: только bench_cli и validate_golden требуют controlled-exec; hotspots, generic fixtures, process inspection, workspace mutation и произвольные команды исключены.
Тесты: соответствие G0 golden inventory, границы профилей, исключённые поверхности, defensive copies.
Следующая задача: G1-04 — measurement bridge с canonical path confinement, schema validation и fail-closed статусов.


### G1 — Мост измерений и леджер — версия 2.0.81 (инкремент G1-08)
Статус: in progress
Закрытая задача: G1-08. В `aether/core/loop.py` добавлена граница доверия для вывода Reverse: вне `<untrusted_data>` доступны только allowlisted enum `status` и целочисленный `exit_code`; сериализованный CLI envelope ограничен 6000 символами и помещается внутрь блока. Добавлен regression test на prompt-injection строку в findings и stderr.
Ограничения: G1-09…G1-12 открыты; свободный текст остаётся доступен модели только как явно недоверенные данные; GROUND и TRACE не завершены, evolution disabled.


### G1 — Мост измерений и леджер — версия 2.0.82 (инкремент G1-09)
Статус: in progress
Закрытая задача: G1-09. `/ledger [limit]` распознаётся только после существующей проверки владельца; отчёт читает SQLite через read-only API и ограничивает выдачу 1–100 наблюдениями. CLI `--mode ledger` использует тот же report contract. Добавлены контрактные тесты команды и clamp лимита.
Ограничения: G1-10…G1-12 открыты; GROUND остаётся in progress, evolution disabled.


### G1 — Мост измерений и леджер — версия 2.0.83 (инкремент G1-10)
Статус: in progress
Закрытая задача: G1-10. В `settings.yaml` добавлен блок `grounding` (`enabled: true`, `mode: shadow`, максимум 3 observation за sleep). `grounding_settings()` fail-closed отклоняет active/unknown mode и возвращает disabled для конфигураций старой версии без секции. Поведение runtime этим инкрементом не переключается.
Ограничения: G1-11…G1-12 открыты; режим active не допускается, `evolution_enabled` остаётся false.


### G1 — Мост измерений и леджер — версия 2.0.84 (инкремент G1-11)
Статус: in progress
Закрытая задача: G1-11 (код и общие CI gates); проверка собственного `aether_sleep` workflow pending. CLI получил `--target`; measurement bridge исполняет read-only профили только при `grounding.enabled=true` и `mode=shadow`. Ночной workflow собирает `health`, inventory каталога корпуса и inventory вложенного mini-project; независимые exit codes не прерывают остальные измерения, сводка пишется в `$GITHUB_STEP_SUMMARY` и полные JSON-результаты остаются в job log.
Ограничения: acceptance sleep dispatch и подтверждение ≥3 persisted observations pending; active mode и evolution disabled.


### G1 — G1-11 fix-forward — версия 2.0.85
Статус: in progress
Ужесточён acceptance step `aether_sleep`: все три измерения должны вернуть `status=completed` и непустой `observation.id`; недостаточное число записей завершает job ошибкой. Все профили по-прежнему запускаются независимо до итогового gate.


### G1-11 acceptance — version 2.0.92

Status: **done**. Exact-SHA nightly dispatch `48019937221` completed successfully for `09e255fae8a04c086ae043522eba4dc962d81ab4`. Aether CI `48019704508`, Capabilities `48019704437`, Structure `48019704400` and Supply chain `48019704471` passed. The workflow persisted state before the final gate; the read-only ledger then verified three unique completed observations for the same SHA and the stable Actions runner class `gh-linux-x64-ubuntu26-20261129.15.1`. The cron remains configured, but the Actions history has no scheduled 03:00 UTC run; the root cause is unknown, so the exact-SHA dispatch gate is retained.

### G1-12 — documentation and version closure

Status: **in progress**. T2-07 was pulled forward by explicit owner authorization. Critic and rollback use the same settings allowlist; nested and rejected paths have parity tests. The isolated `reverse-evolution-test` workflow-run drill successfully reverted a deliberately failing one-file evolution commit (rollback run `48019109786`, revert commit `4ddffbfdcd02a15bb35c47ab84893c7c51d5c8c8`). Production `evolution_enabled` remains false.


### G2-02 — graph v1→v2 migration and atomic persistence — increment 2.0.97

Status: **done**. Exact-SHA acceptance commit `61a2de5fc85f21da8daa1ecc4a2ec4043a3fb086`: Aether CI 48036479335, Capabilities 48036479324, Structure 48036479082, Supply chain 48036479305 — all success.

- `load_graph` reads legacy v1 and returns a v2-normalized in-memory representation without changing the file.
- The first successful `save_graph` persists schema v2. Legacy nodes without a type receive `concept`; legacy relations `focuses_on` and `prefers` remain accepted. Other missing provenance defaults conservatively to `origin=hypothesis`, active status and empty evidence references; module paths are derived only from their stable `module:<path>` IDs.
- Legacy edge IDs are deterministic. Writes use a same-directory temporary file, fsync and atomic replace. A 2 MiB limit is checked before replacement.
- Tests cover empty and populated v1, idempotent migration, malformed versions/shapes, failed replacement, size-limit rejection and `add_fact` persistence.
- Sharding remains a deliberate no-op until the 2 MiB limit is approached; no graph indexing is enabled by this task.


### G2-03 — deterministic structural indexer — increment 2.0.98

Status: **done**. Exact-SHA acceptance: `04aaedb607775065cfac96cbd656fef1d8355758`; Aether CI 48040207907, Capabilities 48040207798, Structure 48040207826, Supply chain 48040207871 — all success.

- Added `aether/skills/structural_indexer.py` with recursive TypeScript discovery, symlink exclusion, bounded depth, SHA-256 content hashes, exported names, relative import resolution, test relationships and MCP/CLI registration nodes.
- Node identities use repository-relative paths, so duplicate basenames remain distinct. The method is versioned as `indexer@1`.
- Indexing is explicit and deterministic; it does not run from the pulse path, invoke a model or execute repository commands.
- Non-structural graph knowledge is retained. E1 evidence attachment and incremental no-op persistence remain G2-04; repo_inspector integration remains G2-05.
- Tests cover nested paths, duplicate basenames, index.ts resolution, symlink cycles/files, external imports and graph preservation.
- Exact-SHA Aether CI, Capabilities, Structure and Supply chain all passed: 48040207907, 48040207798, 48040207826 and 48040207871.


### 2.0.102 fix-forward

Aether CI on 2.0.101 reported 135 passing / 4 failing. The old cognitive-pipeline fixtures expected implicit hypothesis edges to propagate and used `add_fact` to create an unearned high-confidence edge; both assumptions conflict with G3. Fixtures now mark measured provenance explicitly and test contradictions against an already measured high-confidence edge. Two test modules also lacked `pytest` imports. These are corrected without relaxing the E0 cap or default activation exclusion. Re-acceptance passed: Exact-SHA acceptance on `158ce7661c66e88d2755cfe731121fe97a1e5551`: Aether CI 48075548740 (139 Aether/Reverse tests passed; Docker benchmark/validate and isolated sandbox passed), Capabilities 48075548676, Structure 48075548903, Supply chain 48075548712 — all success.


### G4 controlled runner increment — 2.0.104

- Added a fixed Docker-only runner for `bench_cli` and `validate_golden`; arbitrary command/target input is rejected. It persists two Observations plus M-03/M-07 samples and E2 evidence. After seven same-SHA, same-host runs with CV within the registry threshold, it may emit E3 M-03 evidence and persist a host-scoped baseline.
- Added weekly/manual `.github/workflows/aether_measure.yml`, report artifact retention (30 days) and SQLite ledger persistence.
- Exact-SHA acceptance passed: Exact-SHA acceptance on `5f6b301ab4c032b8c449f9d8bd97f80fd138de72`: Aether CI 48078138704 (143 tests passed; Docker benchmark/validate and isolated candidate sandbox passed), Capabilities 48078138666, Structure 48078138507, Supply chain 48078138613 — all success. M-01/M-02/M-04/M-05/M-06/M-08, baseline comparison, seeded regression and zero-run calibration remain open.| **Статус фаз** | **G0: done**; **G1: done**; G2: **in progress** (G2-04 accepted); G3: **in progress** (accelerated 7/7 passed; 48h/3 scheduled-night gate 0/3); G4: **in progress** (accelerated acceptance passed in run 48138960773; long-term monitoring remains open); G5: **in progress** (G5-01 planner committed, exact-SHA verification pending; motivation tasks approved, not implemented); G6: **in progress** (Critic v2 shadow); G7: **not started** |

| Поле | Значение |
|---|---|
| Документ | `docs/AETHER_GROUNDING_ROADMAP.md` |
| Версия документа | 1.1 (учтены прямая поставка ассистентами в `main` и разрешение вложенных каталогов; см. §17) |
| Дата | 2026-12-08 |
| Парный документ | `docs/AETHER_GROUNDING_SPEC.md` (требования GR-xx, KPI K-x, инварианты I-x, риски RK-x) |
| Старт от | Reverse / Aether **2.0.45**, `evolution_enabled: false` |
| Результат | **2.3.0** — Aether с рабочим леджером измерений, графом на доказательствах, реальными кодлетами/драйвами и Critic v2 |
| Статус фаз | **G0: done**; **G1: done**; G2: **in progress** (G2-04 accepted); G3: **in progress** (48h/3 consecutive scheduled-night gate; 0/3 scheduled reports so far; accelerated 7/7 graph checks passed; seven-day monitoring continues non-blocking); G4: **in progress** (20-sample same-code run 48134790322 exposed M-04/M-06 noise in the 7-sample calibration window; M-04/M-06 baseline min_runs=21 and same-code control_min_runs=10; candidate comparisons retain 21 per arm; CV threshold unchanged; rerun pending); G5: **not started**; G6: **in progress** (Critic v2 shadow implementation); G7: **not started** |

> Словарь статусов как в `ROADMAP.md`: done / in progress / not started / open / partial / pending verification. Галочка `[x]` ставится только при наличии кода, автоматической проверки и записанного run ID.

**Статус GROUND на 2026-12-08 (G1 закрыта; product version 2.0.110).** G0-01 выполнен в 2.0.46; G0-02, G0-03, G0-06 и G0-08 — в 2.0.47; G0-07 и G0-09–G0-11 реализованы в 2.0.48; Biome fixture corrections выпущены в 2.0.49–2.0.53; nested probe работает внутри реального checkout; 2.0.54 исправляет генерацию исходных файлов; 2.0.55 ограничивает временный Knip project только nested fixture; 2.0.56 переносит в него intentional Knip ignores; 2.0.57 восстанавливает mental_simulation API; 2.0.58 добавляет controlled-execution CLI gates и Docker acceptance для benchmark/validate; 2.0.59 подключает gate helpers в CLI; 2.0.60 нормализует TypeScript-форматирование и синхронизирует Biome schema. 2.0.61 исправляет CLI acceptance harness: benchmark/validate проходят только с явным CONTROLLED_EXECUTION, allowlist и временным корнем. G0 закрыта на SHA `577c219edb22b38d487f15f60cb55ebf2b0a3c49`: Aether CI 47971783788, Capabilities 47971783810, Structure 47971784010 и Supply chain 47971783822 — все четыре зелёные. G0-04 подтверждена реальными benchmark/validate в Docker; G0-05: две серии по 10/10 успешных прогонов, CV 8,55 % и 3,02 %, объединённый CV 6,46 % (high-load flag=true в обоих запусках; калибровка отдельных метрик остаётся задачей G4). Nested-fixture/tooling probe зелёный. G0-01…G0-12 закрыты; G1-01 (идемпотентная миграция SQLite ledger schema) реализована в 2.0.63 и проверена; G1-02 (Pydantic Observation/Evidence/Profile contracts) реализована и проверена в 2.0.64; G1-03 (fixed allowlisted profile registry) реализована в 2.0.65; G1-04 реализована и проверена на SHA `64024be30a77bc9c5ceb659a807ccdb7cf036f5c` (Aether CI 47985186944, Capabilities 47985187116, Structure 47985186935, Supply chain 47985187012; workflow dispatch probe 47985358650); G1-05 реализована и проверена на SHA `83084b369ecf88e55057dc021cd1c76c7d52a7fd` (Aether CI 47986031919, Capabilities 47986031953, Structure 47986031894, Supply chain 47986031983; workflow dispatch probe 47986201817); G1-06 CLI (measure/ledger) реализована и проверена на SHA `26043fc90a28340b7d70f3c9d1ebca1979a52514` (Aether CI 47987275668, Capabilities 47987275617, Structure 47987275637, Supply chain 47987275591; workflow dispatch probe 47987457973). Первичный сбой из-за отсутствующего импорта `json` исправлен в 2.0.74. G1-07 corpus v0 добавлена в 2.0.76; первичный Aether CI прошёл 173 теста, но format gate выявил четыре TypeScript fixture-файла. 2.0.77 форматировала их в два пробела, но canonical TypeScript printer использует четыре; 2.0.78 применяла четыре пробела, но три файла всё ещё отличались quote style; TypeScript printer использует одинарные кавычки. 2.0.79 применяла single quotes и четыре пробела, но printer также удаляет пустые строки между top-level statements. 2.0.80 удаляет эти строки и обновляет digest. Exact-SHA verification pending. G1-08 реализована в 2.0.81: raw Reverse CLI output помещается в явный `<untrusted_data>` блок; вне блока передаются только enum `status` и числовой `exit_code`. Injection regression test добавлен. G1-09 реализована в 2.0.82: добавлена owner-команда `/ledger`, использующая bounded read-only ledger report; CLI и чат используют единый контракт. G1-10 реализована в 2.0.83: конфигурация `grounding.enabled: true` допускается только с `mode: shadow`; отсутствующая секция в legacy settings возвращает disabled. G1-11 реализована в 2.0.84: sleep workflow запускает `health`, `source_inventory` для `tests/aether/corpus` и вложенного `mini-project`, а сводка записывается в GitHub Actions job summary. Добавлен обязательный acceptance gate: все три JSON-ответа должны содержать `status=completed` и `observation.id`; иначе sleep job красный. G1-11 принята: sleep dispatch 48019937221 и Aether CI 48019704508 прошли на SHA `09e255fae8a04c086ae043522eba4dc962d81ab4`; Capabilities 48019704437, Structure 48019704400 и Supply chain 48019704471 также зелёные. Read-only ledger после persistence подтвердил три записи для этого SHA (`obs_742dd051eaa942e29fb2807073a4d75a`, `obs_dbcc9e5d4f6d4546aa37eebd40cefd97`, `obs_bbbe26d8a08d45b79dd4332356edee62`) с `host_class=gh-linux-x64-ubuntu26-20261129.15.1`. `grounding.enabled=true` только в shadow; `evolution_enabled=false`. G1-12 закрыта в 2.1.0; G2-01 и G2-02 закрыты; следующий этап — G2-03.

**Delivery checkpoint — 2026-12-08 (code SHA `174b0dd577bd4bccae1fbfe818a7f1432529a1c0`; state commit `36d67ea4844f78c02c92d1185ea7c887e117eff1`).** Structural indexing is now provenance-backed: `indexer@2` attaches E1 to structural nodes and hyperedges, rotates evidence on content changes, and is a no-op on an unchanged second pass. `repo_inspector.inspect_repository` delegates to the indexer while retaining the external-root compatibility path. The nightly sleep cycle indexes the real graph, evaluates it in shadow mode without writing proposed confidence back, checks I-1…I-7, compares confidence deltas and publishes a summary. Successful nightly run **48087436701** recorded 162/162 structural nodes with E1, 390 E1-backed edges, zero invariant findings, zero confidence discrepancies >0.2, and 5/5 scheduled read-only observations. The initial report was push-triggered and does not count as a scheduled soak night. G3-06 now requires three consecutive scheduled-night reports spanning at least 48 hours, with complete E1 coverage, zero invariant findings and zero unexplained confidence discrepancies; the seven-day long-term monitor continues in the background and no longer blocks this limited transition. The owner is notified before any shadow→active change.

The G4 pipeline now records M-01 build time inside the fixed Docker sandbox, M-02 test-suite time on the CI runner, M-03 benchmark, M-07 golden validation, and nightly M-04/M-05/M-06/M-08 read-only profile samples. Baselines are host- and code-fingerprint-scoped and calibrate only after each metric's registered minimum; quality-gate output is currently `insufficient_data`, as expected for the first run. Successful measurement run **48087436811** persisted the ledger; seeded 20+20 regression is wired for a tagged/manual run but is not yet accepted. G3/G4 phases remain **in progress**; source evolution remains disabled.

**G4 seeded positive-control — 2026-12-08.** Real runner workflow **48088689459** (commit `05480dd9a57d014851efe990018f81afc4ebe3b0`, artifact **16180466575**) executed 20 interleaved baseline + 20 candidate repetitions. M-03 baseline median **23.93 ms** (CV **3.74%**); candidate median **31.65 ms** (CV **5.06%**), a **32.3% increase**. The detector returned `regression`, `noisy=false`; the +25% seeded scenario was detected. The quality gate correctly remains `insufficient_data` for M-01…M-08 because multi-run baselines are not calibrated yet; `evolution_blocking=true`. The positive-control criterion is met; false-positive-rate validation and the seven-run baselines remain open.

---

## 1. Как идёт поставка

### 1.1. Особенности процесса (учтены в планировании)

- Владелец не копирует и не загружает файлы в репозиторий. Изменения вносят ИИ-ассистенты напрямую в `main` через коннекторы/плагины GitHub: без новых веток, pull request, ZIP-архивов и дополнительных подтверждений; ссылка `main` обновляется только перемоткой (fast-forward) от ожидаемого SHA, force-push запрещён (`AGENTS.md` §3). Описания прежнего процесса (`AGENTS.md` §3.0, `docs/GITHUB.md`, README: веб-интерфейс на планшете, загрузка файлов, ZIP-фолбэк, PR-проверки) устарели и обновляются в G0-09.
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
9. Все изменения фазы вносятся прямыми мелкими коммитами в `main` (fast-forward от ожидаемого SHA, без веток, PR, ZIP и force-push); после каждого коммита `main` остаётся рабочим.
10. Новые механизмы по умолчанию выключены или в режиме «тень»; миграции и форматы обратно совместимы.
11. Если проверка после пуша красная, следующий коммит исправляет вперёд или откатывает revert-коммитом; фаза не закрывается, пока итоговый SHA не получил зелёные запуски.

### 1.3. Принцип «флаг → тень → боевой режим»

Каждый новый механизм сначала пишет данные «в тени» (не влияя на поведение пульса и чата), затем отображается владельцу, и только после накопления данных начинает влиять на кодлеты, драйвы и Critic. Это позволяет откатить влияние флагом `grounding.*` без потери накопленных данных. В модели прямой поставки без предмерджевой проверки принцип обязателен: код может попасть в `main` до того, как кто-то проверил его поведение, поэтому поведенческое изменение всегда отделено от вливания кода и включается отдельным коммитом по объективным критериям (G3-06, G5-07).

### 1.4. Вложенные каталоги разрешены

Любая вложенность допустима (`src/`, `tests/`, `aether/`, корпус). Прежние ограничения — плоский `src/` (`AGENTS.md` §2) и правила `tests/check-structure.mjs` (глубина, импорты «не покидают плоский `src/`») — снимаются в G0, **до** появления первого вложенного файла. Порядок: (1) обратно совместимое обновление инструментов и зелёные проверки на плоской раскладке; (2) тест-фикстуры вложенной структуры; (3) только затем вложенные файлы в продукте. Перенос существующих файлов в подкаталоги этим этапом не планируется.

---

## 2. Обзор фаз

| Фаза | Название | Версия | Зависит от | Оценка (рабочих сессий с ассистентом / календарно) | Главный результат | Откат |
|---|---|---|---|---|---|---|
| **G0** | Разведка, контракты, процесс и вложенность | 2.0.46 | — | 5–7 / ≈ 1.5–2 нед. | Golden-образцы вывода Reverse, ADR, актуальные правила процесса, инструменты готовы к вложенным каталогам | Изменения обратно совместимы; откат revert-коммитом |
| **G1** | Мост измерений и леджер | 2.1.0 | G0 | 6–8 / ≈ 2 нед. | Профили, `Observation`, таблицы леджера, `--mode measure`, `/ledger`, nightly shadow evidence | **done**; `grounding.enabled=true` только с `mode=shadow`; evolution выключена |
| **G2** | Структурный индексатор и граф v2 | 2.1.1 | G1 | 6–8 / ≈ 2 нед. | Граф с реальными узлами/рёбрами, E1-доказательства, `content_hash` | Миграция v2→v1 не нужна: граф перестраивается индексатором; файл v1 сохраняется копией |
| **G3** | Движок доказательств и противоречий | 2.1.2 | G2 | 5–6 / ≈ 1.5 нед. | Уверенность по классам, потолок E0, устаревание, противоречия, `coherence` | Флаг `grounding.engine=shadow` — расчёт без записи в граф |
| **G4** | Измерение производительности и корректности | 2.2.0 | G1, G2 | 8–10 / ≈ 3 нед. | Корпус, реестр метрик, базы, чередуемые прогоны, детектор регрессий, `aether_measure.yml` | Отключение workflow; данные остаются в леджере |
| **G5** | Планировщик, реальные кодлеты, драйвы и мотивационные сигналы | 2.2.1 | G3, G4 | 5–6 / ≈ 2 нед. (оценка уточняется) | Приоритизация измерений; типизированные Knowledge Gap, Information Gain, Prediction Error, Novelty, Actionability и Growth proxy; shadow Research Goals; реальные драйвы | `grounding.codelets=legacy`; мотивация остаётся shadow |
| **G6** | Critic v2 и интерфейс владельца | 2.3.0 | G3, G4, G5 | 5–6 / ≈ 2 нед. | Critic по графу и базам, `/measure`, `/coverage`, расширенный `/graph`, отчёты | `grounding.critic=legacy` |
| **G7** | Стабилизация (soak) и приёмка этапа | 2.3.x | G6 | 3–4 / ≥ 2 нед. (минимум 14 ночей) | KPI K-1…K-11 достигнуты, отчёт о границах, решение go/no-go | Остановка расписаний; состояние сохраняется |


**Утверждённая интеграция внутренней мотивации (R&A 3.0, 2026-12-08).** Подробная спецификация: [AETHER_MOTIVATION.md](AETHER_MOTIVATION.md). Это расширение существующих фаз G5–G7, а не новая дорожка. G5-01 (планировщик измерений) остаётся отдельной задачей; предлагаемые следующие элементы:
- **G5-02:** типизированные сигналы Knowledge Gap, Information Gain, Prediction Error, Novelty, Goal Relevance, Actionability, Resource Cost и Evidence Quality; все сигналы shadow-only.
- **G5-03:** предрегистрация прогнозов до измерений и noise-aware Prediction Error; surprise не является доказательством или самостоятельной наградой.
- **G5-04:** иерархия Owner/System/Development/Research Goals и генерация Research Goal предложений без права на самовольное исполнение.
- **G6-03:** структурированная Reflexion после существенных действий/неудач; уроки сохраняются как проверяемые гипотезы, не как автоматически истинные факты.
- **G7:** soak мотивационного контура: калибровка, повторяемость, novelty decay, no-action, соблюдение бюджетов, отсутствие циклов и обходов Critic.
Все пункты выше — утверждённый план, не заявление о реализации. Переключение в active требует отдельных критериев, тестов и решения владельца; никакое изменение не разрешает source evolution.

Итого при комфортном темпе: **≈ 16–19 недель календарно**, ≈ 43–55 рабочих сессий. Оценка зависит от цикла «коммит в `main` → запуск Actions → разбор сбоя», а не от объёма кода; закладывайте 20–30 % запаса на фазы G4 (шум раннеров) и G7 (ожидание 14 ночей).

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
| G1-11 [x] | Ночной shadow collection: health + corpus + nested mini-project; persist-before-gate и read-only ledger acceptance | `.github/workflows/` 🔒 | sleep 48019937221 success; 3 persisted observations; exact-SHA CI green |
| G1-12 [x] | Документация и синхронизация версий 2.1.0; owner-authorized T2-07 rollback parity pull-forward | docs, scripts, tests | чеклист §1.2 + parity tests + real rollback run 48019109786 |

**Выход фазы.**
- [x] GR-01, GR-02, GR-17 (частично), GR-19 — закрыты.
- [x] Ночной запуск пишет ≥ 3 наблюдения; `/ledger` их показывает.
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
| G2-03 [x] | `structural_indexer.py`: рекурсивный обход `src/**/*.ts`, хеши, импорты (`./`, `../`, `index.ts`), экспорты, регистрации MCP/CLI, связи с тестами; узлы по полному пути; метод версионируется (`indexer@2`) | `aether/skills/` | golden на корпусе и на срезе `src/`; вложенная фикстура (одноимённые файлы, симлинк-цикл) |
| G2-04 [x] | Каждый структурный факт → E1 с `input_hash`; E1 обновляется при смене content hash, неизменённый проход — no-op | `aether/skills/structural_indexer.py` | `test_structural_e1.py`; Aether CI 48087436775 |
| G2-05 [x] | `repo_inspector.inspect_repository` делегирует индексатору; поля `indexed/total/coverage` и внешний source-root API сохранены | `aether/skills/repo_inspector.py` | Aether CI 48087436775 |
| G2-06 | `--mode index [--full]` и `/graph` с отображением `confidence/origin/evidence` | `main.py`, comms 🔒 | контрактные тесты |
| G2-07 [x] | Инварианты I-1…I-7 проверяются тестами и в nightly shadow report на реальном графе | `aether/core/evidence.py`, sleep workflow | Aether sleep 48087436701: 0 findings |
| G2-08 [x] | Ночной цикл обновляет структурный граф до консолидации и публикует отчёт | `.github/workflows/aether_sleep.yml` | Aether sleep 48087436701 success |
| G2-09 | Документация, версия 2.1.1 | docs | чеклист §1.2 |

**Выход фазы.**
- [ ] K-1: 100 % `src/**/*.ts` (на любой глубине) — узлы с E1-доказательством.
- [ ] I-1…I-7 выполняются на реальном графе (запуск Actions).
- [ ] Повторный `index` без изменений даёт нулевой diff (K-5, структурная часть).
- [ ] `reverse_mastery` в этой фазе остаётся 0 по новому определению (нет поведенческих доказательств) — это ожидаемо и фиксируется в отчёте, чтобы не имитировать прогресс.

**Ограничения (запись в CAPABILITIES).** Разбор текстовый; динамические импорты и реэкспорты могут быть не учтены; уверенность E1 ограничена 0.8.

---

## 6. G3 — Движок доказательств и противоречий (2.1.2)

**Цель.** Уверенность в графе вычисляется из доказательств по §4 спецификации и защищена от «накачки» моделью.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G3-01 | 🔒 `aether/core/evidence.py`: классы E0–E4, формула `1 − Π(1 − w·q)`, дедупликация `(method, input_hash)`, `q_fresh`, `q_age` | core | табличные тесты формулы, граничные случаи |
| G3-02 | 🔒 Потолок 0.30 для рёбер только с E0; добавление гипотез LLM только как `origin=hypothesis` | core, `memory.py`/`loop.py` | тест GR-06 |
| G3-03 | 🔒 Устаревание: смена `content_hash` → `status=stale`, постановка в `measure_queue` | core | тест GR-07 |
| G3-04 | 🔒 Противоречия: запись, снижение `coherence`, приоритет 1.0, ручное закрытие через `/ledger` | core, comms | тест GR-08 |
| G3-05 [x] | Shadow-оценка без записи в граф; сравнение прежней/предлагаемой уверенности и отчёт дельт | `aether/core/sleep_engine.py` | Aether sleep 48087436701: 0 delta >0.2 |
| G3-06 | Переключение `grounding.engine`: `shadow` → `active` после 3 последовательных scheduled-night отчётов за ≥ 48 часов; 7/7 независимых ускоренных проверок; 100% E1 для структурных узлов; 0 нарушений I-1…I-7 и 0 расхождений confidence > 0.2. Семидневный мониторинг продолжается в фоне и не блокирует этот ограниченный переход. Отдельный коммит, журнал и уведомление владельца; возврат флага в `shadow` обязателен и проверяем | config 🔒 | новый soak-report gate |
| G3-07 | Исключить гипотезы из `spreading_activation` по умолчанию (I-3) | `hypergraph.py` 🔒 | property-тест |
| G3-08 | Документация, версия 2.1.2 | docs | чеклист §1.2 |

**Выход фазы.**
- [ ] GR-05, GR-06, GR-07, GR-08 закрыты.
- [ ] K-4 достигнут: нет рёбер `confidence > 0.5` без доказательства ≥ E1.
- [ ] Тест «модель не может поднять уверенность выше 0.30 без внешнего доказательства» зелёный.
- [ ] Критерии G3-06 выполнены, режим переведён в `active` отдельным коммитом, переключение записано в журнале.

---

## 7. G4 — Измерение производительности и корректности (2.2.0)

**Цель.** Появляется внешний, независимый от эволюции набор проверок: корректность на golden и производительность с шумовыми порогами.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G4-01 | Корпус v1: `bench/` (CPU-, I/O-, startup-сценарии), `expected/` (golden для `validate`) | `tests/aether/corpus/` 🔒 | детерминизм |
| G4-02 | 🔒 `aether/config/metrics.yaml`: M-01…M-08, шумовые пороги, число прогонов, CV | config | валидация схемы |
| G4-03 | `bench_cli`, `validate_golden` и M-01 `ci_build` выполняются в фиксированной Docker-песочнице; M-02 `ci_test` — фиксированный CI test-suite runner | `aether/bridge/` | реальные CI наблюдения; профильный набор ещё требует полной приёмки |
| G4-04 [x] | Медиана/MAD/ДИ, CV, host/code-fingerprint-scoped `baselines`, статус `noisy`; baseline `min_runs=21` для M-04/M-06, `control_min_runs=10` только для same-code negative control; live candidate comparison остаётся 21/arm | bridge/core 🔒 | G4 run 48138960773: 8/8 baselines calibrated; M-04/M-06 n=21; CV thresholds unchanged |
| G4-05 | Детектор регрессий; E3 M-03 только после 7 повторов на том же host/code fingerprint | core 🔒 | seeded 20+20 control in 48138960773 detected regression; E3 persistence/provenance check remains open |
| G4-06 [x] | 🔒 `aether_measure.yml`: ежедневное расписание + `workflow_dispatch`, Docker sandbox, артефакты 30 дней, ledger persistence и общий concurrency lock | workflows | measurement run 48087436811 success |
| G4-07 [x] | Серия повторных zero-change запусков; CV/noise calibration по каждому metric/host; пороги не ослаблять без отчёта | config 🔒 | G4 run 48138960773: 20 real no-change observations split 10+10; same-code gate passed |
| G4-08 [x] | Seeded regression: 20 interleaved baseline + 20 candidate; +25% workload detected on real runner | workflows | Run 48088689459: +32.3%, CV 3.74%/5.06%, `regression`, not noisy |
| G4-09 [x] | Гейт качества вычисляется и выводится; на первой серии корректно сообщает `insufficient_data` | core 🔒 | measurement run 48087436811 |
| G4-10 | Ретенция и сводки (GR-16) | storage 🔒 | тест свёртки |
| G4-11 | Документация, версия 2.2.0 | docs | чеклист §1.2 |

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
| G5-01 | 🔒 `aether/core/planner.py`: приоритет по §8.2, бюджет запуска, детерминированные тай-брейки, запись `planned_json` | core | GR-11 |
| G5-02 | 🔒 `NoveltyScorer` (Jaccard по последним 20 эпизодам) | `attention.py` | юнит-тесты |
| G5-03 | 🔒 `ReverseAnomalyCodelet` на данных леджера (регрессии, противоречия, серии отказов) | attention | тест на синтетическом леджере |
| G5-04 | 🔒 `CuriosityCodelet`/`HomeostasisCodelet` по очереди и границам драйвов | attention | юнит-тесты |
| G5-05 | 🔒 Реальные драйвы: `reverse_mastery`, `allowlist_mastery`, `coherence`, `efficiency`, `curiosity` | `homeostasis.py` | совпадение с ручным подсчётом на фикстуре (GR-12) |
| G5-06 | Режим `grounding.codelets=shadow`: считаем и логируем рядом со старыми, но выбор внимания остаётся прежним; отчёт различий за 3 последовательные scheduled-night отчёта и ≥ 7 независимых детерминированных сравнений, spanning ≥ 48 часов. Семидневный мониторинг продолжается в фоне | core | сравнительный отчёт |
| G5-07 | Переключение в `active` после 3 последовательных scheduled-night отчётов за ≥ 48 часов и ≥ 7 независимых сравнений: 0 падений конвейера, пульс ≤ +5 с, сообщение владельца всегда выигрывает. Семидневный мониторинг продолжается в фоне. Отдельный коммит, журнал, `legacy` для отката и уведомление владельца | config 🔒 | — |
| G5-08 | Ночной запуск: `measure --plan` в рамках бюджета 20 мин | workflows 🔒 | замер времени |
| G5-09 | Документация, версия 2.2.1 | docs | чеклист §1.2 |

**Выход фазы.**
- [ ] GR-11, GR-12 закрыты.
- [ ] K-2 ≥ 0.40 промежуточно (итоговый порог 0.60 — на G7); K-3 растёт по неделям.
- [ ] Пульс не медленнее более чем на 5 с; ночной план ≤ 20 мин (K-8).
- [ ] Критерии G5-07 выполнены, переключение записано в журнале.

---

## 9. G6 — Critic v2 и интерфейс владельца (2.3.0)

**Цель.** Решения Critic опираются на граф и базы; владелец видит, что именно измерено и насколько этому можно верить.

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| G6-01 [x] | 🔒 Critic v2: условие `no_baseline`, риск по графу, структурное сопоставление с рефлексиями, логирование компонентов оценки, ссылки на доказательства | `critic.py` | Aether CI 48138960868 (164 tests); Capabilities 48138960711; Structure 48138960740; Supply chain 48138960628 |
| G6-02 [x] | 🔒 Требование: `expected_effect` ссылается на метрику реестра (изменение схемы/промпта `experiment.py`) | experiment/schemas | Aether CI 48138960868 (164 tests); Capabilities 48138960711; Structure 48138960740; Supply chain 48138960628 |
| G6-03 | `/measure` (read-only, ≤ 5 наблюдений, ≤ 60 с, лимит частоты) | comms 🔒 | контрактный тест |
| G6-04 | `/coverage`, расширенный `/graph`; три категории ответов: измерено / выведено / гипотеза | comms 🔒, main | GR-14 |
| G6-05 | Отчёт в PWA: компактная карточка «покрытие и доверие» (без токенов и секретов); данные из ответа Worker/Actions | `aether-ui/` | `node --check`, ручной просмотр |
| G6-06 | Ночной отчёт: что измерено, что устарело, открытые противоречия, топ-5 «слепых» модулей | sleep/comms | снимок отчёта |
| G6-07 | Гейт §7.2 показывается в отчётах (не блокирует) | core | три исхода |
| G6-08 | Документация, версия 2.3.0 | docs | чеклист §1.2 |

**Выход фазы.**
- [ ] GR-13, GR-14, GR-18, GR-19 закрыты.
- [ ] Любая гипотеза без свежей базы отклоняется (K-11 = 100 % на тестовом наборе).
- [ ] Владелец прошёл сценарии: `/measure`, `/coverage`, `/ledger`, `/graph` в приватном чате и в Issues, результат записан.

---

## 10. G7 — Стабилизация и приёмка этапа (2.3.x)

**Цель.** Доказать устойчивость на времени и принять решение, пригоден ли набор метрик как основа для эволюции.

| ID | Задача | Результат |
|---|---|---|
| G7-01 | Soak: ≥ 14 ночей подряд без непонятных сбоев; все сбои зафиксированы в леджере и объяснены | K-10 |
| G7-02 | Повторные калибровочные «нулевые» запуски; перенастройка порогов, если дрейф | Обновлённый `metrics.yaml`, запись в журнал решений |
| G7-03 | Проверка роста хранилища (память, граф, артефакты) | K-9, при необходимости включение шардирования |
| G7-04 | Проверка воспроизводимости на двух независимых запусках одного коммита | K-5 |
| G7-05 | Аудит принципов P-1…P-8: нет путей, где LLM повышает уверенность без доказательства; нет утечек недоверенного текста в промпты | Запись в `AUDIT.md` (новая строка аудита) |
| G7-06 | Итоговый отчёт о границах: что измерено, где, с какой уверенностью; какие метрики `noisy`; известные ограничения индексатора | `docs/AETHER_GROUNDING_REPORT.md` |
| G7-07 | Решение go/no-go по подключению гейта §7.2 к конвейеру эволюции (отдельный этап, не часть GROUND). Это продуктовое решение владельца, а не подтверждение поставки кода | Запись владельца |
| G7-08 | Финальная синхронизация документации и версий | чеклист §1.2 |

**Выход этапа.** См. §12 (критерии приёмки) и §15 спецификации.

---

## 11. Контрольные точки (milestones) и показатели по фазам

| Веха | После фазы | Что должно быть видно владельцу |
|---|---|---|
| **M1 «Первое наблюдение»** | G1 | `/ledger` показывает реальные наблюдения Reverse с хостом, временем и дайджестом |
| **M2 «Граф ожил»** | G2 | В графе сотни реальных рёбер с доказательствами E1; `/graph` отвечает по существу |
| **M3 «Доверие считается»** | G3 | Каждое ребро показывает уверенность и её источник; гипотезы LLM помечены и ограничены |
| **M4 «Есть линейка»** | G4 | Недельный запуск даёт метрики корректности и производительности с базами и шумом |
| **M5 «Aether сам выбирает, что мерить»** | G5 | Ночной план измерений собирается планировщиком; драйвы отражают реальность |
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
| Красный `main` после прямого коммита | Fix-forward или revert-коммитом в рамках текущей сессии; новые изменения поверх красного `main` не вносятся (RK-9) |
| Инструмент репозитория не принимает вложенность | Не создавать вложенные файлы в продукте до исправления инструмента; обратно совместимая правка (G0-10) или запись ограничения в ADR (RK-11) |

---

## 13. Календарный план (ориентир; неделя = 5 рабочих дней)

| Нед. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17–19 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G0 | ■ | ■(½) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| G1 |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |  |  |
| G2 |  |  |  |  | ■ | ■ |  |  |  |  |  |  |  |  |  |  |  |
| G3 |  |  |  |  |  |  | ■ | ■(½) |  |  |  |  |  |  |  |  |  |
| G4 |  |  |  |  |  |  |  | ■(½) | ■ | ■ | ■ |  |  |  |  |  |  |
| G5 |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |  |  |  |
| G6 |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■ |  |  |
| G7 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ■ | ■■ |

Параллельное ведение G3 и G4 сокращает общий срок примерно на 1.5–2 недели при наличии ресурсов; по умолчанию план линейный.

---

## 14. Реестр рисков по фазам (кратко; полный перечень — RK-1…RK-12 в спецификации)

| Фаза | Главный риск | Ранний сигнал | Ответ |
|---|---|---|---|
| G0 | Расхождение сигнатур с предположениями (RK-7) | Ошибка парсинга образцов | Исключить/переопределить профиль |
| G1 | Выход за пределы корня при нормализации путей | Негативные тесты красные | Блокирующий дефект, фикс до слияния |
| G2 | Индексатор пропускает конструкции (RK-3) | Расхождение golden после правок `src/` | Добавить `limitations`, расширить шаблоны, не повышать вес E1 |
| G3 | Двойной учёт одного доказательства | Property-тест дедупликации красный | Исправить ключ дедупликации |
| G4 | Шум раннера (RK-1) | CV > 10 % после калибровки | Перевод в информационные, опора на корректность |
| G4 | Песочница не запускает сценарии корпуса (Q-3) | Нет вывода `benchmark` в песочнице | Запасной вариант: внешний таймер сценариев |
| G5 | Драйверы «пляшут» из-за малых выборок | Скачки `efficiency` >0.3 за сутки | Сглаживание, минимальные окна |
| G6 | Critic отклоняет всё (слишком строгие условия) | 100 % `no_baseline` при свежих базах | Проверить срок свежести (14 дней) и привязку метрик |
| G7 | Нестабильность ночных запусков | Падения по таймаутам/правам | Разбор через `AI-DEBUG-SUMMARY`, исправление, перезапуск счётчика 14 ночей |
| G0 | Инструменты ломаются на вложенности (RK-11) | Красные `structure`/сборка после правки | Обратно совместимое обновление, revert-коммит, повтор на временной фикстуре |
| Все | Красный `main` после прямого коммита (RK-9) | Красные Actions на итоговом SHA | Fix-forward или revert, не накапливать коммиты поверх красного `main` |

---

## 15. Журнал фаз (шаблон для заполнения)

Для каждой фазы заводится запись в `docs/ROADMAP.md` (блок *Status at a glance*) и в этот журнал:

```
### Gn — <название> — версия <x.y.z>
Статус: not started | in progress | partial | pending verification | done
Коммиты: <sha7>, <sha7>
Запуски: Aether CI <run>; Capabilities <run>; Structure <run>; Supply chain <run>; <другие>
Закрытые требования: GR-..
Отклонения от плана: ...
Известные ограничения (внесены в CAPABILITIES): ...
Решения владельца: ...
Итоговый SHA и дата приёмки: ...
```

---


### G0 — Разведка, контракты, процесс и вложенность — версия 2.0.62
Статус: done
Коммиты: `9080da1`, `7711833`, `aeb8cbb`, `6dcfabc`, `308a57f`, `577c219`
Запуски: Aether CI 47971783788; Capabilities 47971783810; Structure 47971784010; Supply chain 47971783822; повторный Aether CI для G0-05 47971220087; G0 CLI probe 47907750608
Закрытые требования: G0-01…G0-12; GR-02, GR-20, GR-21, GR-22; Q-1, Q-2, Q-3, Q-7, Q-8
Отклонения от плана: hotspots исключён из G1 allowlist (Reverse требует CONTROLLED_EXECUTION для host process profiling); fixtures исключён как generic caller-authored command runner. Reverse evidence доступен через MCP, но не через CLI.
Известные ограничения: runner high-load flag=true в двух zero-run сериях; CV остаётся ниже 10 %, но G4 обязан откалибровать шум отдельно для каждой метрики. Grounding runtime и evolution не включены.
Решения владельца: Gemini candidate запрещён до завершения G4; `evolution_enabled` остаётся `false`.
Итоговый SHA и дата приёмки: `577c219edb22b38d487f15f60cb55ebf2b0a3c49`, 2026-12-08.

### G1 — Мост измерений и леджер — версия 2.0.70 (инкремент G1-04)
Статус: in progress
Коммиты: `339f097`, `c9ebca9`, `64024be`
Запуски: Aether CI 47985186944; Capabilities 47985187116; Structure 47985186935; Supply chain 47985187012; Aether workflow dispatch probe 47985358650 — все success на SHA `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`.
Закрытые задачи: G1-01…G1-04. G1-04 добавляет фиксированный read-only runner, path confinement (включая симлинки и `..`), bounded process tree/output/timeout, profile JSON validation, SHA-256 payload/target digest и SQLite Observation persistence.
Отклонения от плана: controlled-exec профили намеренно возвращают unavailable до G4 Docker measurement runner; произвольные аргументы отклоняются. Raw Reverse output не сохраняется; в леджере остаются дайджест, числовая/enum сводка и относительные пути.
Известные ограничения: сбор профилей ещё не подключён к CLI, pulse или sleep; G1-05…G1-12 открыты. Профили benchmark/validate не запускаются этим мостом до G4.
Решения владельца: владелец разрешил Gemini в рамках плана и будущий запуск эволюции после всех ворот; до G4 Gemini-кандидаты не генерировать, `evolution_enabled: false`.
Итоговый SHA и дата проверки инкремента: `64024be30a77bc9c5ceb659a807ccdb7cf036f5c`, 2026-12-08.

### G1 — Мост измерений и леджер — версия 2.0.72 (инкремент G1-05)
Статус: in progress
Коммиты: `83084b3`
Запуски: Aether CI 47986031919; Capabilities 47986031953; Structure 47986031894; Supply chain 47986031983; Aether workflow dispatch probe 47986201817 — все success на SHA `83084b369ecf88e55057dc021cd1c76c7d52a7fd`.
Закрытая задача: G1-05. Сохранён legacy `reverse_adapter.run_reverse` и его узкий allowlist; все восемь measurement profiles остаются отдельным реестром; default response shape, argv и timeout закреплены тестами; `optimize` отклоняется.
Отклонения от плана: нет. Legacy adapter намеренно не расширен до произвольных CLI-команд; измерительный bridge вызывается отдельно.
Известные ограничения: G1-06…G1-12 открыты; controlled-exec profiles остаются недоступны до G4.
Решения владельца: Gemini разрешён по плану; evolution остаётся выключенной до прохождения всех GROUND/TRACE ворот.
Итоговый SHA и дата проверки инкремента: `83084b369ecf88e55057dc021cd1c76c7d52a7fd`, 2026-12-08.

### G1 — Мост измерений и леджер — версия 2.0.75 (инкремент G1-06)
Статус: in progress
Коммиты: `9967aa6` (первичная реализация, Aether CI: 99 passed / 1 failed), `26043fc` (fix-forward).
Запуски fix-forward SHA `26043fc90a28340b7d70f3c9d1ebca1979a52514`: Aether CI 47987275668; Capabilities 47987275617; Structure 47987275637; Supply chain 47987275591; Aether workflow dispatch probe 47987457973 — все success.
Закрытая задача: G1-06. CLI `--mode measure --profile` вызывает только фиксированный профиль; `--dry-run` показывает профиль и не исполняет Reverse; `--mode ledger --limit N` читает ограниченную сводку через SQLite `mode=ro` без миграции/записи и без raw output.
Исправление: первичный CI выявил отсутствующий `import json` в read-only ledger decoder; добавлен импорт и проверки декодированных полей. Проверки не ослаблялись.
Ограничения: G1-07…G1-12 открыты; `--plan` и controlled-exec остаются вне G1-06.
Решения владельца: Gemini разрешён в рамках плана; production evolution остаётся выключенной до всех GROUND/TRACE ворот.
Итоговый SHA и дата проверки инкремента: `26043fc90a28340b7d70f3c9d1ebca1979a52514`, 2026-12-08.

### 15.3. G1-11 nightly acceptance — 2.0.92

- Exact source SHA: `09e255fae8a04c086ae043522eba4dc962d81ab4`.
- Aether CI `48019704508`, Capabilities `48019704437`, Structure `48019704400`, Supply chain `48019704471` — all success.
- Sleep dispatch `48019937221` — success; post-persistence read-only ledger confirmed three completed observations for this SHA: health `obs_742dd051eaa942e29fb2807073a4d75a`, corpus `obs_dbcc9e5d4f6d4546aa37eebd40cefd97`, nested mini-project `obs_bbbe26d8a08d45b79dd4332356edee62`.
- Runner class: `gh-linux-x64-ubuntu26-20261129.15.1`. Persistence commit `db65f5bc47b38f5c42dd14b786c08ccf85fab3a0` changed only `aether/memory/memory.db`; knowledge graph remained at 93 nodes / 0 hyperedges.

### 15.4. G1-12 and T2-07 pull-forward — 2.1.0

- T2-07 owner authorization recorded 2026-12-08. Shared settings-backed allowlist, segment-aware `**` matcher, Critic/shell parity corpus and nested positive/negative rollback tests are delivered.
- Parity exact SHA `cb11d1a9381036a9622d71f29a86ff6e016aa28e`: Aether CI `48015846020`, Capabilities `48015846023`, Structure `48015845905`, Supply chain `48015846084` — all success.
- Real workflow-run rollback in `reverse-evolution-test`: candidate `64cc1ade59a49625dc5cd57e2e07580e48e5cbc9`; rollback run `48019109786` success; revert `4ddffbfdcd02a15bb35c47ab84893c7c51d5c8c8` on remote main.
- README, AGENTS §5, D-07, Architecture, Capabilities, TRACE decisions, audit and execution checkpoint synchronized. G1 exit criteria met; production evolution remains disabled.

## 16. После этапа (не входит в GROUND, только направления)

1. **Подключение гейта к эволюции.** Гейт §7.2 как обязательное условие кандидата; затем провальный дрил отката и первый пробный кандидат (остаток R-21). Решение — отдельное, на основании отчёта G7.
2. **Измерение целей владельца.** Явная команда `/measure <path>` с подтверждением цели запуска (не поставки кода) и песочницей для внешних бинарников и проектов (в рамках Reverse legacy-треков и политики из `SECURITY.md`).
3. **Углубление графа.** Узлы функций для самых «горячих» модулей, связи по данным профилирования.
4. **Рефлексии на данных.** Ночная LLM-рефлексия получает структурные факты (расхождения, регрессии, слепые зоны), а не пересказ эпизодов.
5. **Хранилище.** При превышении лимитов git — вынос леджера в отдельное хранилище с сохранением хеш-цепочки и ссылок на доказательства.

---

## Accelerated G3/G4 diagnostic and measurement correction — 2.0.105 (2026-12-08)

Run **48101695721** прошёл 7/7 независимых G3 shadow-проверок реального графа, нарушений инвариантов — 0. G4 выполнил 14 controlled-suite повторов; seeded M-03 20+20 контроль обнаружил регрессию. Семь метрик откалиброваны, M-04 корректно заблокировал приёмку из-за шума. Причина найдена: длительность включала подготовительные операции и отдельный запуск `node --version`. Теперь таймер охватывает только bounded analyzer subprocess; ежедневный runner 48108610641 записал M-04/M-05/M-06. В ускоренном run 48107263654 все восемь baseline откалиброваны, но same-code контроль выявил ранние выбросы M-04/M-05. Следующий run 48108610623 использует пять прогревов и 21 измерение для M-04/M-05/M-06, а отрицательный контроль сравнивает последние 14 измерений как две группы 7+7. Результат: **passed**; G3 7/7, 162/162 узлов с E1, 390/390 evidence-backed edges, coherence 1.0, ноль нарушений инвариантов; G4 все восемь baseline откалиброваны, все same-code контроли стабильны, seeded M-03 20+20 обнаружил регрессию +30,2% без шума. Календарный soak остаётся отдельным обязательным этапом. M-08 сравнивает нормализованный семантический digest, исключая случайные ID, временные метки и пути артефактов. Порог CV не снижен. Ускоренные проверки не заменяют семидневный календарный soak; `evolution_enabled: false`.

## G3/G4 implementation checkpoint — 2.0.104 (2026-12-08)

Status: **implementation increment delivered; exact-SHA CI acceptance passed**: Exact-SHA acceptance on `5f6b301ab4c032b8c449f9d8bd97f80fd138de72`: Aether CI 48078138704 (143 tests passed; Docker benchmark/validate and isolated candidate sandbox passed), Capabilities 48078138666, Structure 48078138507, Supply chain 48078138613 — all success. G2-04 (E1 attachment and incremental indexing) remains an upstream dependency and is not claimed complete. G3/G4 therefore remain in progress.

### G3 — Evidence & Contradiction Engine

- Implemented `aether/core/evidence.py`: E0–E4 weights, noisy-OR confidence, deduplication by `(method,input_hash)`, quality/coverage/freshness decay, changed-input stale penalty, E0 cap 0.30, deterministic evidence IDs and persistence.
- E1 may be stored without an Observation because deterministic source indexing is not a Reverse measurement. E2–E4 require completed Observations. E3 requires at least three distinct completed Observations on one host, a registered performance metric and CV within that metric's threshold. E4 requires an explicit session identifier; external hash-chain verification remains a separate prerequisite.
- Added stale-node/incident-edge marking and remeasurement queueing; high-confidence edge replacement is refused and contradictions are recorded. Measurement-vs-baseline contradiction helper uses the baseline CI plus three noise bands. Contradictions enqueue affected nodes at priority 1.0; manual resolution requires an explicit owner-authorized call.
- Added shadow graph evaluation and coherence score. The evaluator returns a proposed snapshot and does not write confidence changes to the knowledge graph.
- Hypothesis facts are capped at 0.30 and excluded from spreading activation unless a caller explicitly opts in.
- Added I-1…I-7 graph invariant checker. Referential I-5 checks require the caller to supply the evidence lookup; CI integration is still pending.
- Not complete: indexer-to-E1 attachment, incremental no-op indexing (G2-04), daily shadow reports, seven-day G3-06 evidence and any active-mode transition. Engine remains shadow-only.

### G4 — Measurement & Regression Engine

- Existing deterministic CPU/I/O/startup corpus is retained (G4-01 foundation).
- Added protected `aether/config/metrics.yaml` with M-01…M-08, direction, units, profiles, noise thresholds, minimum sample counts and CV ceilings (G4-02).
- Added `aether/core/metrics.py`: strict registry validation, finite sample validation, median/MAD, robust deterministic 95% median interval, CV, strict A/B interleaving validation, directional regression detection and fail-closed informational quality gate.
- Added provenance-bound metric-sample persistence and per-(metric, SHA, host) baseline upsert/read. E3 evidence admission checks three completed same-host observations and registered metric CV.
- Controlled execution still fails closed outside the existing Docker acceptance boundary. The production `aether_measure.yml` schedule, calibrated zero-run thresholds, 20+20 real-run seeded regression, nightly artifact retention and automatic E3 generation from the runner are not delivered yet.
- The quality gate is informational only and explicitly evolution-blocking; no evolution workflow consumes it.

### Acceptance boundary

- New tests cover formulas, E0 ceiling, freshness/coverage, stale queueing, shadow non-mutation, hypothesis activation exclusion, registry, statistics, interleaving, quality-gate fail-closed behavior and ledger persistence.
- Exact-SHA acceptance on `158ce7661c66e88d2755cfe731121fe97a1e5551`: Aether CI 48075548740 (139 Aether/Reverse tests passed; Docker benchmark/validate and isolated sandbox passed), Capabilities 48075548676, Structure 48075548903, Supply chain 48075548712 — all success. No phase is marked done before all remaining phase criteria pass.
- `grounding.engine=shadow`, `grounding.mode=shadow`, `security.evolution_enabled=false` remain unchanged. No live candidate generation or application is enabled.

---

## 17. История изменений документа

| Версия | Дата | Изменения |
|---|---|---|
| 1.0 | 2026-12-07 | Первая редакция |
| 1.1 | 2026-12-07 | Процесс: владелец не копирует файлы, ассистенты вносят изменения прямыми коммитами в `main` через коннекторы/плагины без веток, PR, ZIP и подтверждений (§1.1, §1.2 п. 9–11, §1.3). Добавлен §1.4: любые вложенные каталоги разрешены. G0 расширена (G0-09…G0-12: правила процесса, инструменты и вложенность; оценка 5–7 сессий). Переключения `shadow` → `active` (G3-06, G5-07) переведены с «решения владельца» на объективные критерии с записью в журнале. K-1 и индексатор — `src/**/*.ts`. Обновлены оценки (≈ 16–19 недель, 43–55 сессий), календарь, условия остановки, риски, шаблон журнала |


### G1 — Мост измерений и леджер — инкремент 2.0.63
Статус: in progress
Коммит G1-01: `bfe01833d37a7abd32ecf6c0d64a048551b52836`
Запуски G1-01: Aether CI 47973212655; Capabilities 47973212707; Structure 47973212800; Supply chain 47973212801 — все зелёные.
Закрытые задачи: G1-01 (schema_version v1; measurement_runs, observations, metric_samples, baselines, evidence, contradictions, measure_queue; legacy rows preserved).
Тесты: migration from legacy database, idempotent repeat, foreign-key rejection.
Следующая задача: G1-03 — fixed allowlisted profile registry.
Ограничения: bridge, profile registry, collection, ledger CLI и sleep integration ещё не реализованы; grounding.enabled=false, evolution remains disabled.


### G1-02 — Контракты Observation, Evidence и Profile — инкремент 2.0.64
Статус: done
Коммит: `01236bb651ddb461f8eb05624c75bb88a52d68b6`
Запуски: Aether CI 47973746039; Capabilities 47973745960; Structure 47973746000; Supply chain 47973745971 — все зелёные.
Изменения: строгие Pydantic-модели v2, диапазоны/форматы hash, status и evidence class enums, bounded args/limits, host metadata.
Тесты: JSON round-trip и отрицательные случаи для duration, repo_sha, quality, evidence class, timeout и mode.
Ограничения: модели не создают записи в ledger автоматически.


### G1-03 — Реестр фиксированных профилей — инкремент 2.0.65
Статус: in progress до exact-SHA Actions
Коммит: ожидает проверки
Профили: health, analyzers, source_inventory, dependencies, binary_header, compare_runs, bench_cli, validate_golden.
Безопасность: только bench_cli и validate_golden требуют controlled-exec; hotspots, generic fixtures, process inspection, workspace mutation и произвольные команды исключены.
Тесты: соответствие G0 golden inventory, границы профилей, исключённые поверхности, defensive copies.
Следующая задача: G1-04 — measurement bridge с canonical path confinement, schema validation и fail-closed статусов.


### G1 — Мост измерений и леджер — версия 2.0.81 (инкремент G1-08)
Статус: in progress
Закрытая задача: G1-08. В `aether/core/loop.py` добавлена граница доверия для вывода Reverse: вне `<untrusted_data>` доступны только allowlisted enum `status` и целочисленный `exit_code`; сериализованный CLI envelope ограничен 6000 символами и помещается внутрь блока. Добавлен regression test на prompt-injection строку в findings и stderr.
Ограничения: G1-09…G1-12 открыты; свободный текст остаётся доступен модели только как явно недоверенные данные; GROUND и TRACE не завершены, evolution disabled.


### G1 — Мост измерений и леджер — версия 2.0.82 (инкремент G1-09)
Статус: in progress
Закрытая задача: G1-09. `/ledger [limit]` распознаётся только после существующей проверки владельца; отчёт читает SQLite через read-only API и ограничивает выдачу 1–100 наблюдениями. CLI `--mode ledger` использует тот же report contract. Добавлены контрактные тесты команды и clamp лимита.
Ограничения: G1-10…G1-12 открыты; GROUND остаётся in progress, evolution disabled.


### G1 — Мост измерений и леджер — версия 2.0.83 (инкремент G1-10)
Статус: in progress
Закрытая задача: G1-10. В `settings.yaml` добавлен блок `grounding` (`enabled: true`, `mode: shadow`, максимум 3 observation за sleep). `grounding_settings()` fail-closed отклоняет active/unknown mode и возвращает disabled для конфигураций старой версии без секции. Поведение runtime этим инкрементом не переключается.
Ограничения: G1-11…G1-12 открыты; режим active не допускается, `evolution_enabled` остаётся false.


### G1 — Мост измерений и леджер — версия 2.0.84 (инкремент G1-11)
Статус: in progress
Закрытая задача: G1-11 (код и общие CI gates); проверка собственного `aether_sleep` workflow pending. CLI получил `--target`; measurement bridge исполняет read-only профили только при `grounding.enabled=true` и `mode=shadow`. Ночной workflow собирает `health`, inventory каталога корпуса и inventory вложенного mini-project; независимые exit codes не прерывают остальные измерения, сводка пишется в `$GITHUB_STEP_SUMMARY` и полные JSON-результаты остаются в job log.
Ограничения: acceptance sleep dispatch и подтверждение ≥3 persisted observations pending; active mode и evolution disabled.


### G1 — G1-11 fix-forward — версия 2.0.85
Статус: in progress
Ужесточён acceptance step `aether_sleep`: все три измерения должны вернуть `status=completed` и непустой `observation.id`; недостаточное число записей завершает job ошибкой. Все профили по-прежнему запускаются независимо до итогового gate.


### G1-11 acceptance — version 2.0.92

Status: **done**. Exact-SHA nightly dispatch `48019937221` completed successfully for `09e255fae8a04c086ae043522eba4dc962d81ab4`. Aether CI `48019704508`, Capabilities `48019704437`, Structure `48019704400` and Supply chain `48019704471` passed. The workflow persisted state before the final gate; the read-only ledger then verified three unique completed observations for the same SHA and the stable Actions runner class `gh-linux-x64-ubuntu26-20261129.15.1`. The cron remains configured, but the Actions history has no scheduled 03:00 UTC run; the root cause is unknown, so the exact-SHA dispatch gate is retained.

### G1-12 — documentation and version closure

Status: **in progress**. T2-07 was pulled forward by explicit owner authorization. Critic and rollback use the same settings allowlist; nested and rejected paths have parity tests. The isolated `reverse-evolution-test` workflow-run drill successfully reverted a deliberately failing one-file evolution commit (rollback run `48019109786`, revert commit `4ddffbfdcd02a15bb35c47ab84893c7c51d5c8c8`). Production `evolution_enabled` remains false.


### G2-02 — graph v1→v2 migration and atomic persistence — increment 2.0.97

Status: **done**. Exact-SHA acceptance commit `61a2de5fc85f21da8daa1ecc4a2ec4043a3fb086`: Aether CI 48036479335, Capabilities 48036479324, Structure 48036479082, Supply chain 48036479305 — all success.

- `load_graph` reads legacy v1 and returns a v2-normalized in-memory representation without changing the file.
- The first successful `save_graph` persists schema v2. Legacy nodes without a type receive `concept`; legacy relations `focuses_on` and `prefers` remain accepted. Other missing provenance defaults conservatively to `origin=hypothesis`, active status and empty evidence references; module paths are derived only from their stable `module:<path>` IDs.
- Legacy edge IDs are deterministic. Writes use a same-directory temporary file, fsync and atomic replace. A 2 MiB limit is checked before replacement.
- Tests cover empty and populated v1, idempotent migration, malformed versions/shapes, failed replacement, size-limit rejection and `add_fact` persistence.
- Sharding remains a deliberate no-op until the 2 MiB limit is approached; no graph indexing is enabled by this task.


### G2-03 — deterministic structural indexer — increment 2.0.98

Status: **done**. Exact-SHA acceptance: `04aaedb607775065cfac96cbd656fef1d8355758`; Aether CI 48040207907, Capabilities 48040207798, Structure 48040207826, Supply chain 48040207871 — all success.

- Added `aether/skills/structural_indexer.py` with recursive TypeScript discovery, symlink exclusion, bounded depth, SHA-256 content hashes, exported names, relative import resolution, test relationships and MCP/CLI registration nodes.
- Node identities use repository-relative paths, so duplicate basenames remain distinct. The method is versioned as `indexer@1`.
- Indexing is explicit and deterministic; it does not run from the pulse path, invoke a model or execute repository commands.
- Non-structural graph knowledge is retained. E1 evidence attachment and incremental no-op persistence remain G2-04; repo_inspector integration remains G2-05.
- Tests cover nested paths, duplicate basenames, index.ts resolution, symlink cycles/files, external imports and graph preservation.
- Exact-SHA Aether CI, Capabilities, Structure and Supply chain all passed: 48040207907, 48040207798, 48040207826 and 48040207871.


### 2.0.102 fix-forward

Aether CI on 2.0.101 reported 135 passing / 4 failing. The old cognitive-pipeline fixtures expected implicit hypothesis edges to propagate and used `add_fact` to create an unearned high-confidence edge; both assumptions conflict with G3. Fixtures now mark measured provenance explicitly and test contradictions against an already measured high-confidence edge. Two test modules also lacked `pytest` imports. These are corrected without relaxing the E0 cap or default activation exclusion. Re-acceptance passed: Exact-SHA acceptance on `158ce7661c66e88d2755cfe731121fe97a1e5551`: Aether CI 48075548740 (139 Aether/Reverse tests passed; Docker benchmark/validate and isolated sandbox passed), Capabilities 48075548676, Structure 48075548903, Supply chain 48075548712 — all success.


### G4 controlled runner increment — 2.0.104

- Added a fixed Docker-only runner for `bench_cli` and `validate_golden`; arbitrary command/target input is rejected. It persists two Observations plus M-03/M-07 samples and E2 evidence. After seven same-SHA, same-host runs with CV within the registry threshold, it may emit E3 M-03 evidence and persist a host-scoped baseline.
- Added weekly/manual `.github/workflows/aether_measure.yml`, report artifact retention (30 days) and SQLite ledger persistence.
- Exact-SHA acceptance passed: Exact-SHA acceptance on `5f6b301ab4c032b8c449f9d8bd97f80fd138de72`: Aether CI 48078138704 (143 tests passed; Docker benchmark/validate and isolated candidate sandbox passed), Capabilities 48078138666, Structure 48078138507, Supply chain 48078138613 — all success. M-01/M-02/M-04/M-05/M-06/M-08, baseline comparison, seeded regression and zero-run calibration remain open.


**G5-10 delivery checkpoint — product 3.1.0/3.1.2.** Added evidence-gated typed motivation assessments (`motivation@1`), deterministic shadow ranking, and a separate `allowlist_mastery` competence field. The scoring weights are provisional and shadow-only. The first exact-SHA Capabilities run 48153318172 exposed stale 2.0.x assumptions in the capability suite; fix-forward updates the version contract in 3.1.2. Aether CI, Capabilities and Structure must pass on the fix-forward SHA before G5-10 is checked off. G3 scheduled-night and G4 long-term acceptance gates remain unchanged.
