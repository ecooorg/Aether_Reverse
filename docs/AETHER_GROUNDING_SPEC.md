# Aether Grounding — спецификация этапа «настоящие измерения и граф на реальных данных»

| Поле | Значение |
|---|---|
| Документ | `docs/AETHER_GROUNDING_SPEC.md` |
| Версия документа | 1.2 (профили сверены с реальными CLI-образцами G0-01; см. §16) |
| Дата | 2026-12-07 |
| Базовая версия продукта | Reverse / Aether **2.0.45** (Q partial; `evolution_enabled: false`) |
| Целевые версии | **2.1.x – 2.3.x** (см. `AETHER_GROUNDING_ROADMAP.md`) |
| Парный документ | `docs/AETHER_GROUNDING_ROADMAP.md` |
| Статус | G0 and G1 done; G2 in progress (G2-06 delivery pending exact-SHA CI); G3 in progress (7 registered graph-verification scenario iterations pending); G4 in progress (E3 provenance and GR-16 compaction implementation pending exact-SHA CI); G5 in progress (G5-01/G5-10 shadow foundations delivered); G6 in progress; G7 in progress (G7-03 read-only storage telemetry foundation delivered; 9 registered retention/recovery scenario iterations remain to be evidenced). Всё ниже — нормативные требования и проектные решения; фазовый статус — в ROADMAP.md |

> Нумерация. В репозитории `R-xx` — это идентификаторы находок аудита (например, R-21), а `A–Q` — продуктовые патчи. Чтобы не путать, этот этап называется **GROUND**, требования — **GR-xx**, фазы — **G0–G7**.

---

## 1. Контекст и проблема

### 1.1. Историческое исходное состояние (по коду и данным архива 2.0.45)

**Важно:** таблица B-1…B-8 фиксирует исходную точку проектирования GROUND, а не текущее состояние Aether. Текущий статус реализации и более поздние доказательства находятся в `docs/ROADMAP.md` и журнале `docs/AETHER_GROUNDING_ROADMAP.md`.

| # | Наблюдение | Где видно |
|---|---|---|
| B-1 | Граф знаний пуст: `nodes = 0`, `hyperedges = 0` | `aether/memory/knowledge_graph.json` |
| B-2 | В БД 7 эпизодов, 0 рефлексий, 0 записей `evolution_log`; `reverse_mastery = 0` | `aether/memory/memory.db`, `aether/state/homeostasis.json` |
| B-3 | Мост к Reverse разрешает только `doctor`, `analyzers`, `--help`; тест закрепляет это (`SAFE_COMMANDS == {"doctor","analyzers","--help"}`) | `aether/bridge/reverse_adapter.py`, `tests/reverse/test_adapter.py` |
| B-4 | Индексатор добавляет по одному узлу `module` на файл `src/*.ts` с `sti = 0.25` (обход нерекурсивный, `glob("*.ts")`); рёбер, хешей содержимого и доказательств нет | `aether/skills/repo_inspector.py` |
| B-5 | Кодлеты выдают константные тексты и константные `urgency`/`novelty`; `ReverseAnomalyCodelet` смотрит лишь на результат `doctor` | `aether/core/attention.py` |
| B-6 | Critic: `score = 0.9` при пути из allowlist, минус штраф за совпадение строк `risk_factors` с рефлексиями; рефлексий нет, значит критерий почти равен проверке пути | `aether/core/critic.py` |
| B-7 | Драйвы меняются по константным правилам (`+0.08` за пустой пульс, `+0.03` за «Reverse жив») и не влияют на выбор действий | `aether/core/homeostasis.py`, `aether/core/loop.py` |
| B-8 | Критерий успеха эволюции — «сборка и тесты прошли, время валидации не выросло»; внешней метрики качества анализа нет | `docs/AETHER_EVOLUTION.md` |

### 1.2. Проблема

Aether сегодня знает о Reverse только то, что Reverse запускается. Граф знаний, драйвы, Critic и будущая эволюция опираются на пустоту или на константы. Включение эволюции в таком состоянии даст безопасный, но бессмысленный конвейер правок: нечем измерить, стало ли лучше, и не из чего вывести, где риск.

### 1.3. Цель этапа

Превратить Aether из «чата с памятью и оболочкой над `doctor`» в **агента с замкнутым контуром «наблюдение → доказательство → граф → решение»**, где:

1. всё, что граф считает фактом, привязано к воспроизводимому измерению Reverse или детерминированному разбору исходников;
2. LLM-утверждения хранятся как гипотезы и не могут поднять уверенность выше жёсткого потолка без внешнего подтверждения;
3. внимание, драйвы и Critic питаются реальными метриками;
4. появляется независимый от эволюции набор проверок корректности и производительности, который позже станет гейтом для R-21.

5. внутренние драйвы и планировщик получают типизированные сигналы из доказательств, неопределённости и измерений, а не только фиксированные правила;
6. создаётся основание для функциональной самомотивации и shadow Research Goals без разрешения на source mutation (см. [AETHER_MOTIVATION.md](AETHER_MOTIVATION.md)).


### 1.4. Не-цели

- Включение `evolution_enabled` и любой автономной правки исходников.
- Анализ произвольных файлов владельца (бинарники, чужие проекты). На этом этапе измеряется только репозиторий и встроенный корпус (см. §6.4).
- Измерения на Windows/macOS: источник измерений — Linux-раннер GitHub Actions (`host_class` фиксируется, межплатформенные выводы запрещены).
- Векторные эмбеддинги, внешние БД, функция-уровневый граф (кроме экспортов модуля), экспозиция Aether как MCP-сервера.
- Переписывание интерфейса чата, кроме новых команд и отчётов (§9).
- Слияние графа Aether с внутренней базой знаний Reverse (`reverse query-knowledge`, Patch Q). Это разные сущности; связь только через ссылки на доказательства.

---

## 2. Принципы (наследуются и уточняются)

| ID | Принцип | Следствие для реализации |
|---|---|---|
| P-1 | Модель предлагает, Reverse измеряет (README, принцип 1) | LLM не создаёт рёбра выше класса E0; повышение только через доказательство |
| P-2 | Каждый факт несёт статус, время, хост, покрытие, ограничения, ссылку на доказательство (README, принцип 2) | Единый конверт `Observation` (§5.1) |
| P-3 | Внешние движки — провайдеры, без тихой симуляции (принцип 3) | Если команда недоступна — запись `unavailable`, а не подставленное значение |
| P-4 | Улучшение времени не доказывает эквивалентность (принцип 6) | Метрики делятся на **производительность** и **корректность**; гейт требует обе (§7) |
| P-5 | Мотивация не является доказательством или полномочием | Драйвы и Research Goals используют только типизированные основания; мотивация не меняет allowlist, protected ring, пороги или право эволюции |
| P-5 | Аналогии и догадки ИИ — гипотезы, отдельно от фактов (принцип 7) | Пространство `origin = hypothesis` в графе и в БД |
| P-6 | Ядро Aether неизменяемо для самого Aether (`protected_paths`) | Изменения в `aether/core/`, `aether/storage/`, `.github/workflows/`, `tests/aether/` вносятся только внешним ИИ-ассистентом прямым коммитом в `main` (§2.1), но не самим Aether и не его эволюцией |
| P-7 | Fail-closed | Неразобранный, усечённый или несоответствующий схеме вывод не становится доказательством |
| P-8 | Детерминизм прежде LLM | Индексация, планирование и расчёт уверенности не вызывают модель и воспроизводимы на одном коммите |

### 2.1. Операционные допущения (действуют с версии 1.1)

**Поставка изменений и модель разработки.**

- Владелец не копирует и не загружает файлы в репозиторий. ИИ-ассистенты сами вносят изменения через GitHub integration, соблюдая expected SHA, fast-forward и запрет force-push/переписывания истории. Независимая работа может идти в отдельных короткоживущих work branches и PR, если это нужно для параллельной разработки; проверенные компоненты интегрируются по готовности. ZIP-фолбэк и ручные инструкции владельцу не используются.
- Разработка ведётся широким параллельным фронтом: ассистент поддерживает общий dependency-aware план G5–G7 и доступных подготовительных задач TRACE, одновременно реализует независимые модули, инструменты, интерфейсы, тесты и observability. Порядок фаз выражает зависимости, но не является очередью ожидания.
- Unit/integration tests и GitHub Actions запускаются постоянно в фоне. Их результаты определяют готовность конкретного компонента к подключению, а не разрешение продолжать независимую разработку. Красный тест блокирует подключение затронутой поверхности; другие workstreams продолжаются изолированно.
- Каждый незавершённый компонент остаётся disabled, shadow, proposal-only или изолированным до прохождения собственных контрактных и затронутых integration/safety gates. `main` сохраняется рабочим; миграции обратно совместимы и идемпотентны.
- Защита ядра от самого Aether остаётся программной (`protected_paths`, Critic, тесты «нет самомодификации»). Параллельная реализация не расширяет полномочия Aether и не меняет критерии допуска.
- Каждое изменение записывается в `CHANGELOG.md`, версии синхронизируются, результаты проверок фиксируются run ID.

**Структура каталогов.** Любые вложенные каталоги разрешены: в `src/`, `tests/`, `aether/`, корпусе измерений и т.д. Раньше `AGENTS.md` §2 и `tests/check-structure.mjs` требовали плоский `src/` и не более одного уровня вложенности вне Aether/тестов; эти ограничения снимаются (задачи G0-09…G0-12) **до** появления первого вложенного файла в продукте. Следствия для этапа:

- обход исходников рекурсивный (`src/**/*.ts`); узел графа однозначно определяется путём от корня, а не именем файла;
- защищённые префиксы (`protected_paths`) действуют на все вложенные каталоги;
- сопоставление путей с `allowed_evolution_paths` использует явную семантику `**`, а не поведение `fnmatch`, где `*` пересекает `/`;
- инструменты, предполагающие плоскую раскладку (перечень — в Q-7), приводятся к вложенности обратно совместимо;
- вложенность разрешена, но не обязательна: этап не требует переносить существующие файлы.

---

## 2.2. Модель разработки: параллельная реализация, избирательное подключение

Реализация GROUND/TRACE не является последовательной очередью, где следующая задача ждёт полного завершения тестов предыдущей. Ассистенты обязаны заранее планировать все независимые компоненты доступных фаз и разрабатывать их параллельно. Проверки выполняются непрерывно в фоне и служат сигналом готовности к интеграции: компонент подключается к следующему runtime-уровню после прохождения его контрактных и затронутых интеграционных/safety-проверок. До этого он остаётся изолированным, выключенным или в shadow/proposal-only режиме. Неуспешный тест блокирует подключение затронутого компонента, но не независимую разработку. Каждый ассистент при старте формирует широкий dependency-aware план с несколькими активными workstreams и следующими действиями; после каждого инкремента продолжает следующий незаблокированный пункт. Подробные операционные правила — в [AGENTS.md §2](../AGENTS.md) и [GROUND roadmap §18](AETHER_GROUNDING_ROADMAP.md).

Примечание: расписание workflow — только механизм запуска эксплуатационных задач. Оно не задаёт срок разработки, не закрывает gate и не используется для расчёта readiness; готовность определяется исключительно evidence и завершёнными verification iterations.

## 3. Целевая архитектура

```
                    ┌─────────────────────────── GitHub Actions ───────────────────────────┐
                    │  aether_sleep (scheduled trigger)      aether_measure (manual/dispatch trigger)         │
                    │   index + read-only measure   perf + correctness in Docker sandbox    │
                    └───────────────┬───────────────────────────┬───────────────────────────┘
                                    │                           │
          ┌─────────────────────────▼──────┐        ┌───────────▼─────────────┐
          │  Measurement Planner           │───────▶│  Measurement Bridge     │──▶ reverse CLI (JSON)
          │  (что мерить сейчас)           │        │  профили, валидация     │
          └──────────▲─────────────────────┘        └───────────┬─────────────┘
                     │ очередь                                  │ Observation
          ┌──────────┴─────────┐   ┌──────────────────┐   ┌─────▼──────────────┐
          │ Structural Indexer │──▶│ Evidence Engine  │◀──│ Measurement Ledger │ (SQLite)
          │(разбор src/**/*.ts)│   │ класс → уверенность│   └────────────────────┘
          └────────────────────┘   └────────┬─────────┘
                                            │ рёбра с evidence_ids
                                   ┌────────▼─────────┐        ┌──────────────────────┐
                                   │ Knowledge Graph v2│───────▶│ Codelets / Homeostasis│
                                   └────────┬─────────┘        │ / Critic v2 / Chat    │
                                            │                  └──────────────────────┘
                                   Contradictions · Staleness · Metrics registry · Baselines
```

### 3.1. Компоненты и их расположение

| Компонент | Назначение | Файл (предлагаемый) | Зона доступа |
|---|---|---|---|
| Measurement Bridge | Запуск allowlisted-профилей Reverse, валидация аргументов и вывода, формирование `Observation` | `aether/bridge/measurement.py` (расширяет `reverse_adapter.py`) | не в `protected_paths`; тесты — в `tests/aether/` |
| Profiles registry | Описание допустимых команд, режимов, схем вывода | `aether/bridge/profiles.py` | то же |
| Ledger | Таблицы наблюдений, образцов метрик, доказательств, баз, противоречий, очереди | `aether/storage/db.py` + миграции | **protected** (для Aether; вносится ассистентом прямым коммитом) |
| Structural Indexer | Детерминированный рекурсивный разбор `src/**/*.ts`: экспорты, импорты, регистрация MCP-инструментов/CLI-команд, связь с тестами | `aether/skills/structural_indexer.py` | Зона III (`aether/skills/`) |
| Evidence Engine | Пересчёт уверенности, устаревание, противоречия | `aether/core/evidence.py` | **protected** |
| Graph v2 | Схема и операции графа с происхождением | `aether/core/hypergraph.py` (+ `schemas.py`) | **protected** |
| Planner | Скоринг и очередь измерений | `aether/core/planner.py` | **protected** |
| Metrics registry | Список метрик, направление, единицы, шумовой порог, профиль | `aether/config/metrics.yaml` | **protected** |
| Corpus | Крошечные детерминированные цели для измерений | `tests/aether/corpus/` + `build_corpus.py` | **protected** |
| Workflows | `aether_measure.yml`, правки `aether_sleep.yml` | `.github/workflows/` | **protected** |

Правило размещения: всё, что принимает решение о доверии (Evidence Engine, Planner, Critic, метрики, корпус), лежит в защищённой зоне и недоступно эволюции. Всё, что лишь собирает данные (мост, индексатор), может позже стать объектом осторожных правок, но на этом этапе — только внешним ассистентом прямым коммитом, а не самим Aether.

### 3.2. Раскладка каталогов (рекомендация, не ограничение)

Любая вложенность допустима. Ниже — предпочтительные места; реализатор вправе выбрать иное, если защитные префиксы и правила §2.1 соблюдены.

| Назначение | Путь |
|---|---|
| Профили моста | `aether/bridge/profiles/<профиль>.py` или единый `profiles.py` |
| Индексатор | `aether/skills/indexer/…` или `structural_indexer.py` |
| Корпус измерений | `tests/aether/corpus/<цель>/…` (любая вложенность) |
| Golden-образцы вывода Reverse | `tests/reverse/samples/<команда>/…` |

Правило защиты: префикс из `protected_paths` защищает весь поддерев (например, `aether/core/grounding/…` защищён так же, как `aether/core/`). Список подкаталогов Aether в `AGENTS.md` §2 перестаёт быть закрытым перечнем (G0-09).

---

## 4. Модель знаний: доказательства и уверенность

### 4.1. Классы доказательств

| Класс | Источник | Вес `w` | Условие |
|---|---|---|---|
| **E0** | Утверждение LLM, гипотеза | 0.15 | Без внешнего подтверждения суммарная уверенность ребра ограничена потолком **0.30** |
| **E1** | Детерминированный разбор исходников индексатором | 0.80 | Версионированный метод, хеш входа записан |
| **E2** | Одиночное измерение Reverse (`Observation` со статусом `completed`, схема валидна) | 0.60 | Хост и коммит записаны |
| **E3** | Реплицированное измерение: ≥ 3 прогона, чередование (interleaved), коэффициент вариации ≤ порога метрики | 0.85 | Только для метрик из реестра |
| **E4** | Подтверждение гипотезы через `validate`/`benchmark` в той же сессии | 0.90 | Гипотеза и доказательство связаны `session_id` |

### 4.2. Формула уверенности

Для ребра с набором независимых доказательств `i`:

```
confidence = 1 − Π (1 − w_i · q_i)
q_i = q_fresh_i · q_cov_i
q_fresh_i = 1.0, если хеш входа совпадает с текущим; 0.5, если изменился (ребро помечается stale)
            дополнительно: max(0.5, 1 − age_days / 180)
q_cov_i   = доля покрытия из поля coverage наблюдения (по умолчанию 1.0)
```

Независимость: доказательства дедуплицируются по ключу `(method, input_hash)`; повтор того же метода на том же входе не увеличивает уверенность. Для E3 реплики одного прогона считаются одним доказательством.

### 4.3. Инварианты графа (проверяются тестами и в CI)

| ID | Инвариант |
|---|---|
| I-1 | Ребро с `confidence > 0.50` имеет ≥ 1 доказательство класса E1 или выше |
| I-2 | У каждого ребра `evidence_ids` непуст, кроме `origin = hypothesis` |
| I-3 | Ребро с `origin = hypothesis` никогда не попадает в `spreading_activation` по умолчанию (только по явному флагу и с пометкой в выводе) |
| I-4 | Ни одно ребро с `confidence > 0.75` не перезаписывается; расхождение создаёт запись в `contradictions` |
| I-5 | `evidence_ids` ссылаются на существующие записи `evidence`, а те — на существующие `observations` |
| I-6 | Узел `module` имеет `content_hash`; при его смене все его рёбра получают `status = stale` в той же операции |
| I-7 | Значения `strength`, `confidence`, `sti` лежат в `[0, 1]` |

### 4.4. Семантика `strength` по типам связей

| Связь | Что значит `strength` |
|---|---|
| `depends_on` (импорт) | 1.0 по факту наличия импорта; не дробится |
| `exposes` (модуль → MCP-инструмент / CLI-команда) | 1.0 по факту регистрации |
| `tested_by` | доля экспортов модуля, упомянутых в тесте (0..1) |
| `measured_as` (модуль → метрика) | нормированный вклад (например, доля времени команды), для которой модуль основной |
| `bottlenecks` | доля общего времени/ресурса, подтверждённая измерением |
| `regressed_by` | нормированная величина регрессии по сравнению с базой (с обрезкой 0..1) |
| `breaks_when`, `optimized_by`, `implements` | как в текущей схеме; создаются только через доказательство класса ≥ E2 или как гипотезы E0 |

### 4.5. Противоречия

Ребро считается противоречащим, если по тому же ключу `(sources, relation, targets)` новое доказательство даёт расхождение `strength` > 0.5 при существующей уверенности > 0.75 **или** новое измерение выходит за доверительный интервал базы (`baselines.ci_low..ci_high`) на ≥ 3 шумовых порога. Действия: запись в `contradictions` (`open`), снижение `coherence`, постановка в очередь планировщика с приоритетом 1.0. Закрытие — только новым измерением; ручная пометка `resolved` допустима владельцем через `/ledger`.

### 4.6. Устаревание

Любое изменение содержимого файла (хеш SHA-256 нормализованного текста) делает связанные рёбра `stale`, умножает `q_fresh` на 0.5 и ставит узел в очередь на повторную индексацию/измерение. Рёбра без обновления более 180 дней опускаются до нижней границы `q_age = 0.5`, но не удаляются.

---

## 5. Модель данных

### 5.1. Конверт `Observation` (JSON Schema, сокращённо)

```json
{
  "id": "obs_<sha256 первых 16 hex от run_id+profile+args+index>",
  "run_id": "run_2026-12-14T03:00:00Z_<repo_sha7>",
  "profile": "source_inventory",
  "command": "source",
  "args": ["tests/aether/corpus/mini-project"],
  "target": "tests/aether/corpus/mini-project",
  "target_hash": "sha256:…",
  "repo_sha": "<40 hex>",
  "reverse_version": "2.1.0",
  "host": {"os": "linux", "arch": "x64", "node": "22.x", "host_class": "gh-ubuntu-latest", "cpus": 4},
  "started_at": "2026-12-14T03:00:12Z",
  "duration_ms": 412,
  "status": "completed",
  "exit_code": 0,
  "payload_digest": "sha256:…",
  "summary": {"files": 12, "imports": 31},
  "coverage": {"files_seen": 12, "files_skipped": 0},
  "limitations": ["textual imports only"],
  "artifact_ref": "actions-artifact://<run>/<name>"
}
```

Допустимые `status`: `completed | failed | timeout | unavailable | rejected | unparsed`. Только `completed` с валидной по схеме профиля структурой может стать доказательством.

### 5.1.1. Pydantic-контракты (реализованы в G1-02)

- `Observation`: идентификаторы `id/run_id`, профиль и команда, фиксированные args, target/target_hash, 40-hex `repo_sha`, версия Reverse, host (OS/arch/Node/host_class/CPU), UTC-время старта, bounded `duration_ms`, status из §5.1, exit code, SHA-256 payload digest, summary, coverage, limitations и artifact_ref.
- `Evidence`: id, optional observation_id (nullable for structural E1), alias `class ∈ E0…E4`, method, SHA-256 input_hash, quality ∈ [0,1], optional session_id и created_at. E2–E4 require a completed Observation; E3 additionally requires ≥3 completed same-host observations and an in-threshold registered metric; E4 requires a session identifier and independent hash-chain verification.
- `Profile`: name, command, fixed_args, mode ∈ {read-only, controlled-exec}, target_scope ∈ {none, repository, corpus}, expected_schema, timeout 1…120 s, max_output_bytes 1…1 MiB, schema_version и description.
- Все три модели запрещают неизвестные поля. Они валидируют контракты, но не выполняют команды и не записывают данные.

### 5.2. DDL (добавляется в `aether/storage/db.py` с таблицей `schema_version`)

```sql
CREATE TABLE IF NOT EXISTS schema_version(\n  id INTEGER PRIMARY KEY CHECK(id = 1), version INTEGER NOT NULL,\n  applied_at TEXT DEFAULT CURRENT_TIMESTAMP);

CREATE TABLE IF NOT EXISTS measurement_runs(
  run_id TEXT PRIMARY KEY, trigger TEXT, repo_sha TEXT, started_at TEXT, finished_at TEXT,
  planned_json TEXT, status TEXT);

CREATE TABLE IF NOT EXISTS observations(
  id TEXT PRIMARY KEY, run_id TEXT REFERENCES measurement_runs(run_id),
  profile TEXT, command TEXT, args_json TEXT, target TEXT, target_hash TEXT,
  repo_sha TEXT, reverse_version TEXT, host_json TEXT, started_at TEXT, duration_ms INTEGER,
  status TEXT, exit_code INTEGER, payload_digest TEXT, summary_json TEXT,
  coverage_json TEXT, limitations_json TEXT, artifact_ref TEXT);

CREATE TABLE IF NOT EXISTS metric_samples(
  id INTEGER PRIMARY KEY, observation_id TEXT REFERENCES observations(id),
  metric_id TEXT, value REAL, unit TEXT, run_index INTEGER, arm TEXT);  -- arm: baseline|candidate|single

CREATE TABLE IF NOT EXISTS baselines(
  metric_id TEXT, repo_sha TEXT, host_class TEXT, n INTEGER, median REAL, mad REAL,
  ci_low REAL, ci_high REAL, noisy INTEGER DEFAULT 0, created_at TEXT,
  PRIMARY KEY(metric_id, repo_sha, host_class));

CREATE TABLE IF NOT EXISTS evidence(
  id TEXT PRIMARY KEY, observation_id TEXT REFERENCES observations(id),
  class TEXT CHECK(class IN ('E0','E1','E2','E3','E4')), method TEXT, input_hash TEXT,
  quality REAL, session_id TEXT, created_at TEXT);

CREATE TABLE IF NOT EXISTS contradictions(
  id INTEGER PRIMARY KEY, edge_key TEXT, existing_json TEXT, proposed_json TEXT,
  status TEXT DEFAULT 'open', opened_at TEXT, resolved_at TEXT, resolution TEXT);

CREATE TABLE IF NOT EXISTS measure_queue(
  id INTEGER PRIMARY KEY, node_id TEXT, reason TEXT, priority REAL,
  status TEXT DEFAULT 'queued', enqueued_at TEXT, started_at TEXT, finished_at TEXT);
```

### 5.3. Схема графа v2 (`knowledge_graph.json`, `schema_version: 2`)

Узел:

```json
{"id": "module:src/analysis-binary.ts", "type": "module", "name": "analysis-binary.ts",
 "path": "src/analysis-binary.ts", "content_hash": "sha256:…", "sti": 0.25,
 "first_seen": "…", "last_verified": "…", "origin": "structural", "updated_at": "…"}
```

Ребро:

```json
{"id": "edge_<hash>", "sources": ["module:src/analysis-binary.ts"], "relation": "depends_on",
 "targets": ["module:src/analysis-binary-parse.ts"], "strength": 1.0, "confidence": 0.8,
 "evidence_count": 1, "evidence_ids": ["ev_…"], "origin": "structural",
 "status": "active", "stale_since": null, "updated_at": "…"}
```

Расширения перечислений (изменение `aether/storage/schemas.py`, вносится ассистентом прямым коммитом): типы узлов `+ test | mcp_tool | cli_command | measurement`; связи `+ tested_by | exposes | measured_as | regressed_by`; `origin ∈ structural | measured | hypothesis`; `status ∈ active | stale | contradicted`. Читатель обязан открывать v1 (пустой) без ошибки и мигрировать при первой записи. Идентификатор узла — `module:<путь от корня репозитория>`; поле `name` — базовое имя для отображения и **не уникально** (допустимы одноимённые файлы в разных каталогах), ключом всегда служат `id`/`path`.

### 5.4. Объём и хранение (граф и БД лежат в git)

| Ограничение | Значение |
|---|---|
| Размер `knowledge_graph.json` | ≤ 2 МиБ; при превышении — шардирование по каталогам/префиксам и индекс шардов |
| Размер `memory.db` | ≤ 8 МиБ; рост ≤ 1 МиБ на 1 000 завершённых workload iterations |
| Что хранится в БД | Только `summary` (≤ 2 КиБ), дайджест и ссылка на артефакт; полный вывод Reverse — в артефакте Actions (хранение 30 дней) |
| Ретенция | Сырые строки `observations` — 90 дней; затем свёртка в суточные агрегаты. Наблюдения, на которые ссылается `evidence`, не удаляются (остаются дайджест и сводка) |
| Конфликты слияния | Состояние коммитится из одного сериализованного job-а (группа `aether-cognitive-lock`); `git_sync` — pull --rebase с повтором, без force-push |

**Реализация GR-16 (3.1.4, exact-SHA CI pending).** Schema v2 adds `daily_observation_summaries` and an idempotent `compact_measurement_ledger()` operation. Rows older than 90 days are aggregated by day/profile/host/repository; non-evidence-linked raw observations and their metric samples are removed, while evidence-linked observations and their digests/summaries are retained. The operation checkpoints/VACUUMs the database and reports whether the 8 MiB guard is met. No evidence-linked observation is deleted.

---

## 6. Мост измерений (Measurement Bridge)

### 6.1. Профили (allowlist)

Мост не принимает произвольные команды. Каждый **профиль** — запись в `profiles.py` со строго заданными командой, аргументами, режимом, схемой ожидаемого вывода, таймаутом и лимитом вывода. Сигнатуры, помеченные «уточнить», подтверждаются на фазе G0 по `reverse --help` и golden-образцам.

| Профиль | Команда Reverse | Режим | Цель | Назначение |
|---|---|---|---|---|
| `health` | `doctor` | read-only | — | Состояние окружения, версия |
| `analyzers` | `analyzers` | read-only | — | Инвентарь провайдеров |
| `source_inventory` | `source <dir>` | read-only | каталог в репозитории или корпусе | Файлы и текстовые импорты |
| `dependencies` | `dependencies <dir>` | read-only | то же | Прямые npm-зависимости |
| `binary_header` | `binary <file>` | read-only | только сгенерированные файлы корпуса | Разбор заголовков ELF/PE/Mach-O |
| `bench_cli` | `benchmark --command node --arg <script> --cwd <corpus-dir> --timeout T --repeat N` | controlled-exec | фиксированный сценарий из корпуса | Производительность; профиль задаёт N ≥ 7 |
| `validate_golden` | `validate --command node --arg <script> --cwd <corpus-dir> --expected <json> --timeout T --repeat N` | controlled-exec | фиксированные пары из корпуса | Корректность на golden-выводе |
| `compare_runs` | `compare <before.json> <after.json>` | read-only | сохранённые результаты | Сравнение базы и кандидата |

Не входят в этап: `hotspots` (G0-01 вернул `partial` в обычном режиме и сообщил о требовании `CONTROLLED_EXECUTION` для host process profiling; нет стабильной цели в корпусе), `fixtures` (generic caller-authored JSON может задавать произвольные команды; безопасный поднабор покрывается фиксированным `validate_golden`), `processes`, `process`, `profile <pid>` (зависят от среды), `android`, `analyze-legacy-*`, `javascript`, `dotnet`, `wasm`, `mcp*`, `setup`, `workspace`, `decide`.

### 6.2. Правила безопасности запуска

1. Только `argv`-список, без оболочки (shell).
2. Пути аргументов нормализуются (`realpath`) и должны лежать внутри `ROOT` либо `tests/aether/corpus/` (на любой глубине); симлинки, выходящие за пределы, отклоняются. Глубина вложенности политикой не ограничивается; технический предел обхода — 32 уровня как защита от циклов, симлинки при обходе каталогов не разворачиваются.
3. Лимиты: таймаут профиля ≤ 120 с (существующая граница `run_reverse`), вывод ≤ 1 МиБ (граница Reverse); превышение → `unparsed`/`timeout`.
4. Профили `controlled-exec` выполняются **только** внутри существующей Docker-песочницы (`--network=none`, read-only вход, tmpfs, лимиты памяти/CPU/процессов, без секретов) с `REVERSE_MODE=CONTROLLED_EXECUTION` и точным `REVERSE_COMMAND_ALLOWLIST` под конкретные сценарии корпуса. Вне песочницы они недоступны (fail-closed).
5. Вывод Reverse всегда валидируется по схеме профиля. Несоответствие → `unparsed`: сохраняется дайджест и причина, доказательство не создаётся.
6. Вывод, содержащий строки из анализируемых файлов, считается недоверенным (prompt-injection). В промпты LLM попадают только числовые и перечислимые поля; свободный текст — внутри явного блока «untrusted data», как это делается для web-результатов.
7. Секреты никогда не передаются в профили; переменные окружения подпроцесса — белый список.
8. Любая ошибка моста возвращается структурно (`status`, `errors`), исключения не пробрасываются в когнитивный цикл.

### 6.3. Режимы запуска

| Контекст | Допустимые профили | Предел |
|---|---|---|
| Пульс (каждые 30 мин, и чат) | Только чтение уже записанного леджера; `health` | 0 дополнительных вызовов LLM, +≤ 5 с к такту |
| Команда владельца `/measure` | Read-only профили, цель — из корпуса/репозитория | ≤ 60 с, ≤ 5 наблюдений за вызов, лимит частоты |
| Ночной сон (`aether_sleep`) | Индексация + read-only профили по плану планировщика | ≤ 20 мин |
| `aether_measure` (по настроенному operational trigger и `workflow_dispatch`) | Все профили, включая `controlled-exec` | Время ограничено заданием; артефакты 30 дней |

### 6.4. Корпус измерений

`tests/aether/corpus/` — защищённая зона. Содержит детерминированные, крошечные цели:

- `mini-project/` — каталог с несколькими `.ts`/`.js` файлами и `package.json` для `source` и `dependencies`, с вложенными подкаталогами (импорты `../`, `index.ts`, одноимённые файлы в разных каталогах);
- скрипт `build_corpus.py`, который при каждом запуске **генерирует** минимальные ELF/PE/Mach-O-заголовки фиксированными байтами (бинарники в git не коммитятся; дайджесты ожидаемых результатов лежат рядом);
- `bench/` — небольшие Node-сценарии с предсказуемой нагрузкой (CPU-bound, I/O-bound, startup);
- `expected/` — golden-JSON для `validate`.

Корпус не меняется эволюцией и менять его можно только вместе с обновлением golden-файлов и записью в журнал решений.

---

## 7. Метрики и гейты

### 7.1. Реестр метрик (`aether/config/metrics.yaml`)

| ID | Метрика | Класс | Направление | Профиль |
|---|---|---|---|---|
| M-01 | `build_time_ms` (`npm run build`) | perf | ↓ лучше | песочница, внешняя команда |
| M-02 | `test_suite_ms` | perf | ↓ | песочница |
| M-03 | `cli_startup_ms` (`reverse doctor`) | perf | ↓ | `bench_cli` |
| M-04 | `binary_header_latency_ms` (корпус) | perf | ↓ | `bench_cli` |
| M-05 | `source_inventory_latency_ms` | perf | ↓ | `bench_cli` |
| M-06 | `dependencies_latency_ms` | perf | ↓ | `bench_cli` |
| M-07 | `golden_pass_rate` | **корректность** | = 1.0 | `validate_golden` |
| M-08 | `analysis_digest_stable` (дайджест вывода анализаторов на корпусе) | **корректность** | = эталону | `source_inventory`/`binary_header` |

Каждая запись содержит: единицу, `noise_threshold` (относительный, по умолчанию 0.10), минимальное число прогонов (по умолчанию 7, чередование arm A/B), допустимый CV для статуса E3, `host_class`.

### 7.2. Гейт качества (будет использоваться эволюцией; на этом этапе только вычисляется и отображается)

Кандидат считается **не ухудшающим**, если одновременно:

1. все метрики корректности (M-07, M-08) равны эталону;
2. ни одна perf-метрика не хуже базы на величину свыше `noise_threshold` с доверительным интервалом, не пересекающим базу;
3. метрика не помечена `noisy` (если помечена, она исключается из гейта, а гейт сообщает об этом явно и не считается пройденным по ней).

Улучшение засчитывается только при выполнении п. 1 (Принцип P-4).

### 7.3. Шум и базы

- Прогоны чередуются (база/кандидат/база/…), как в существующем `benchmark-suite`.
- База хранится по ключу `(metric_id, repo_sha, host_class)`: медиана, MAD, доверительный интервал. Метрика с CV выше порога получает `noisy = 1`.
- Шум раннеров GitHub оценивается на фазе G4 по серии «нулевых» запусков (один и тот же коммит дважды), пороги корректируются по реальному разбросу.

**Итерационный протокол приёмки (решение владельца от 2026-12-08).** G3-06 закрывается только после 7/7 уникальных graph-verification scenario iterations с 100% E1-покрытием структурных узлов, нулём нарушений I-1…I-7 и нулём необъяснённых расхождений confidence > 0.2; scheduled/manual workflow runs являются лишь триггерами сбора evidence и не заменяют сценарии. G4 использует 20 реальных same-code no-change наблюдений на метрику (две непересекающиеся группы 10+10) и seeded positive control 20+20; M-04 и M-06 используют baseline window из 21 последнего наблюдения, поскольку окно из 7 оставалось noisy; `control_min_runs=10` применяется только к 10+10 same-code negative control, а реальные candidate comparisons сохраняют 21 наблюдение на arm; `max_cv=0.10` и все пороги CV/noise не ослабляются. G5 требует 8 зарегистрированных shadow/runtime-safety iterations, G7 — 9 retention/recovery scenario iterations с logical time только для expiry-логики и real infrastructure evidence для reopen/restart/crash/backup. TRACE T3 и ELG-6 должны иметь собственные scenario inventories и независимые evidence manifests; фиксированное календарное ожидание не является критерием готовности.

---

## 8. Алгоритмы

### 8.1. Структурный индексатор (детерминированный, без LLM)

Для каждого файла `src/**/*.ts` (рекурсивный обход, без следования симлинкам, технический предел глубины 32):

1. Прочитать файл, нормализовать переводы строк, посчитать `content_hash`.
2. Извлечь: статические относительные `import … from './x.js'` / `'../y/z.js'` / `'./dir/index.js'` (→ `depends_on` на модуль-цель по полному пути; `.js` → `.ts`; неразрешённые импорты попадают в `limitations`, рёбра по ним не создаются), `export` верхнего уровня (имена сохраняются в `summary`, узлы функций не создаются), регистрации MCP-инструментов и CLI-команд по явным шаблонам (→ `exposes`), упоминания модуля в `tests/*.test.ts` (→ `tested_by`, `strength` = доля экспортов, упомянутых в тесте).
3. Для каждого факта создать доказательство класса E1 (`method = "indexer@<версия>"`, `input_hash = content_hash`).
4. Инкрементально: пропускать файлы с неизменённым хешем; при изменении — пометить рёбра `stale`, пересчитать, закрыть устаревшие.
5. Разбор регулярными выражениями и лёгким токенайзером; полный парсер TypeScript не вводится (нет новых npm-зависимостей). Ограничения метода (динамические импорты, реэкспорты, шаблонные регистрации) записываются в `limitations`.

### 8.2. Планировщик измерений

Кандидаты — узлы `module` и метрики реестра. Приоритет:

```
priority = 0.35·staleness + 0.25·(1 − confidence) + 0.20·sti + 0.10·centrality + 0.10·cost_efficiency
staleness       = 1 для stale; иначе min(1, age_days / 30)
centrality      = нормированная входящая степень depends_on
cost_efficiency = 1 − min(1, ожидаемое_время_с / бюджет_с)
```

Открытое противоречие поднимает приоритет до 1.0. Равные значения разрешаются по `id` (детерминизм). План ограничен бюджетом запуска (число команд, секунды), результат плана записывается в `measurement_runs.planned_json`.

### 8.3. Реальные кодлеты

| Кодлет | Было | Должно быть |
|---|---|---|
| `OwnerCodelet` | как есть | без изменений |
| `NoveltyScorer` (для всех сигналов) | константы | `novelty = 1 − max_i Jaccard(токены(сигнала), токены(episode_i))` по последним 20 эпизодам |
| `ReverseAnomalyCodelet` | смотрит на `doctor` | читает ледже́р: регрессии относительно базы, открытые противоречия, серия `failed/timeout`; `urgency` пропорционален величине отклонения в шумовых порогах |
| `CuriosityCodelet` | константа | берёт верхний элемент очереди планировщика; `novelty` по §выше; `drive_alignment = curiosity` |
| `HomeostasisCodelet` | константа | сигнал при выходе любого драйва за границы (`coherence < 0.5`, `efficiency < 0.4`) |

### 8.4. Драйвы (реальные определения)

| Драйв | Определение |
|---|---|
| `reverse_mastery` | доля модулей `src/**/*.ts` с E1-структурой **и** хотя бы одним поведенческим доказательством (E2+ или `tested_by` со `strength ≥ 0.5`), свежим (≤ 30 дней) |
| `allowlist_mastery` (новый, справочный) | то же, но только для файлов из `allowed_evolution_paths` |
| `coherence` | `1 − открытые_противоречия / max(1, рёбра_с_confidence>0.5)`, обрезка 0..1; плюс штраф за провал гейта |
| `efficiency` | `1 − 0.5·токены_сегодня/лимит − 0.5·min(1, время_запуска_измерений/бюджет)` |
| `curiosity` | `min(1, длина_очереди / 20)`, сглаживание экспонентой 0.8/0.2; прежний прирост за пустые пульсы сохраняется как нижняя добавка ≤ 0.1 |

### 8.5. Critic v2 (изменение защищённого `aether/core/critic.py`)

Дополнительно к проверке путей:

1. **Наличие базы.** Если целевая метрика из `expected_effect` не входит в реестр или нет валидной базы, связанной с актуальными source SHA, runner class и registry revision, — отклонить с причиной `no_baseline`. Возраст записи сам по себе не является критерием готовности.
2. **Риск по графу.** `risk = f(число_зависимых_модулей, наличие tested_by, история regressed_by, открытые противоречия)`; значения берутся из графа, а не из совпадений строк.
3. **Прошлые неудачи.** Совпадение с рефлексиями — по структурным ключам (цель, метрика, исход), а не по подстроке.
4. `approval_score` складывается из компонентов, каждый логируется; `approved = score ≥ critic_min_score` и все жёсткие условия выполнены.
5. Отчёт Critic содержит ссылки на использованные доказательства.

---

## 9. Интерфейсы

### 9.1. CLI (`python -m aether.main`)

| Режим | Действие |
|---|---|
| `--mode index` | Структурная индексация; `--full` игнорирует хеши |
| `--mode measure --profile <id>` | Запуск одного профиля (read-only без песочницы; `controlled-exec` — только в песочнице) |
| `--mode measure --plan` | Построить и выполнить план планировщика в рамках бюджета |
| `--mode ledger --limit N` | Последние наблюдения, базы, противоречия |
| `--mode coverage` | Покрытие модулей доказательствами, драйвы, очередь |

### 9.2. Команды чата (Issues и приватный чат)

| Команда | Результат |
|---|---|
| `/measure [профиль]` | Выполнить read-only профили (≤ 5 наблюдений, ≤ 60 с), вернуть сводку и идентификаторы наблюдений |
| `/coverage` | `reverse_mastery`, `allowlist_mastery`, число узлов/рёбер по происхождению, топ-5 модулей с самым низким покрытием |
| `/ledger [N]` | Последние N наблюдений со статусом, длительностью, дайджестом |
| `/graph [запрос]` | Как сейчас, плюс `confidence`, `origin`, класс и число доказательств, пометки `stale`/`contradicted` |

Ответ владельцу всегда различает: **измерено** (ссылка на наблюдение), **выведено детерминированно** (индексатор), **гипотеза** (E0). `/measure` не запускает профили `controlled-exec`; для них — `workflow_dispatch` на `aether_measure.yml`.

### 9.3. Расширения `settings.yaml`

```yaml
grounding:
  enabled: true
  ledger_retention_days: 90
  max_observations_per_chat_measure: 5
  chat_measure_timeout_seconds: 60
  sleep_measure_budget_seconds: 1200
  profiles_read_only: [health, analyzers, source_inventory, dependencies, binary_header, compare_runs]
  profiles_controlled_exec: [bench_cli, validate_golden]
  evidence_weights: {E0: 0.15, E1: 0.80, E2: 0.60, E3: 0.85, E4: 0.90}
  hypothesis_confidence_cap: 0.30
  stale_quality_factor: 0.5
  age_floor: 0.5
  age_days_full_decay: 180
  graph_size_limit_bytes: 2097152
  source_globs: ["src/**/*.ts"]
  follow_symlinks: false
  max_scan_depth: 32
```

### 9.4. Workflows

- `aether_sleep.yml` (правка): шаги `index` и `measure --plan` (read-only) перед консолидацией памяти.
- `aether_measure.yml` (новый): настроенный operational trigger + `workflow_dispatch`; собирает Reverse, генерирует корпус, строит образ песочницы, запускает `controlled-exec` профили только в песочнице; загружает сырые выводы как артефакт (30 дней); коммитит состояние через `git_sync` с повтором; `concurrency: aether-cognitive-lock`, `cancel-in-progress: false`; права `contents: write`.
- `aether_ci.yml` (правка): прогон новых тестов и проверка инвариантов графа I-1…I-7 на синтетических и реальных данных.

---

## 10. Требования

### 10.1. Функциональные

| ID | Требование | Приоритет | Приёмка |
|---|---|---|---|
| GR-01 | Конверт `Observation` и таблицы леджера согласно §5 | MUST | Миграция идемпотентна; тест схемы; round-trip |
| GR-02 | Профили, валидация путей/аргументов/вывода, статусы по §6 | MUST | Негативные тесты: выход за корень, симлинк, лишний аргумент, огромный вывод, невалидный JSON |
| GR-03 | `controlled-exec` только в песочнице | MUST | Тест: вне песочницы профиль отклоняется; в песочнице — выполняется |
| GR-04 | Структурный индексатор по §8.1, рекурсивный и инкрементальный | MUST | Golden-граф на корпусе и на `src/`; повторный запуск без изменений не меняет файлы |
| GR-05 | Граф v2, миграция из v1, инварианты I-1…I-7 | MUST | Property-тесты инвариантов |
| GR-06 | Evidence Engine по §4.2, дедупликация, потолок для E0 | MUST | Табличные тесты формулы; тест «LLM не поднимает confidence > 0.30» |
| GR-07 | Устаревание по хешу (I-6), повторная постановка в очередь | MUST | Тест: правка файла → рёбра `stale` → задача в очереди |
| GR-08 | Противоречия по §4.5, снижение `coherence` | MUST | Тест: два конфликтующих измерения → запись `open`, перезаписи нет |
| GR-09 | Реестр метрик, базы, чередуемые прогоны, `noisy` | MUST | Тест на синтетическом шуме; серия нулевых запусков |
| GR-10 | Детектор регрессий | MUST | Засеянная регрессия +25 % обнаруживается ≥ 95 % из 20 прогонов; ложных срабатываний ≤ 5 % из 20 нулевых |
| GR-11 | Планировщик по §8.2 | MUST | Детерминизм: одинаковый вход → одинаковый план; тест бюджета |
| GR-12 | Реальные кодлеты и драйвы по §8.3–8.4 | MUST | Юнит-тесты определений; `reverse_mastery` совпадает с ручным подсчётом на фикстуре |
| GR-13 | Critic v2 по §8.5 | MUST | Отклонение без базы; снижение оценки при регрессиях в истории |
| GR-14 | Команды `/measure`, `/coverage`, `/ledger`, расширенный `/graph` | MUST | Контрактные тесты ответов; различение «измерено/выведено/гипотеза» |
| GR-15 | `aether_measure.yml`, правки `aether_sleep.yml` | MUST | Зелёный запуск в Actions, артефакт сохранён, состояние закоммичено |
| GR-16 | Ретенция и ограничения размеров по §5.4 | SHOULD | Тест свёртки; проверка размера в CI |
| GR-17 | Корпус и `build_corpus.py` детерминированны | MUST | Два запуска дают одинаковые дайджесты |
| GR-18 | Гейт качества §7.2 вычисляется и показывается, но ничего не блокирует | SHOULD | Тест трёх исходов: прошёл / не прошёл / недостаточно данных |
| GR-19 | Недоверенные данные не попадают в промпты свободным текстом | MUST | Тест: строка с инъекцией в выводе не доходит до промпта вне блока untrusted |
| GR-20 | Документация синхронизирована (README, ROADMAP, CAPABILITIES, ARCHITECTURE, CHANGELOG, версии, `AGENTS.md` §2/§3/§3.0, `docs/GITHUB.md`) | MUST | Проверка `structure`-workflow и чеклист фазы |
| GR-21 | Произвольная вложенность каталогов: индексатор, мост, Critic и инструменты репозитория корректно работают на любой глубине | MUST | Тесты на фикстурах с `../`-импортами, `index.ts`, одноимёнными файлами, симлинк-циклом и путями с `..`; `tsc`, `biome`, `knip`, `check-structure` принимают вложенный файл; матчер путей с явной семантикой `**` |
| GR-22 | Прямая поставка в `main` без предмерджевой проверки: безопасные значения по умолчанию, обратная совместимость, процедура отката | MUST | Тест: отсутствие секции `grounding` в `settings.yaml` не меняет поведение; код читает данные предыдущей версии; документирована процедура fix-forward/revert |

### 10.2. Нефункциональные

| ID | Требование | Значение |
|---|---|---|
| NR-01 | Производительность пульса | +≤ 5 с, 0 вызовов LLM на новый функционал |
| NR-02 | Воспроизводимость | Один коммит + один корпус → идентичные структурные дайджесты (100 %) |
| NR-03 | Токены | Расчёт графа, планирование, уверенность — без LLM; LLM только для объяснений и гипотез в рамках существующих лимитов (8 вызовов / 12 000 токенов на пульс) |
| NR-04 | Отказоустойчивость | Сбой одного профиля не прерывает запуск; частичный результат фиксируется |
| NR-05 | Совместимость | Поведение Reverse CLI/MCP и публичные API не меняются; допускается обратно совместимая правка конфигураций сборки, линтеров и проверок (`tsconfig`, `knip`, `biome`, `check-structure`) ради вложенности; новых npm-зависимостей нет; Python-зависимости — только из `requirements.txt`, добавления обосновываются отдельно |
| NR-06 | Наблюдаемость | Каждый запуск оставляет `measurement_runs`, список наблюдений и сводку в отчёте Actions; `AI-DEBUG-SUMMARY` остаётся читаемым |
| NR-07 | Приватность | В публичный репозиторий попадают только данные о коде репозитория и корпусе; никакие данные владельца/чата не пишутся в леджер |

---

## 11. Тестовая стратегия

| Уровень | Что проверяется | Где |
|---|---|---|
| Юнит | Формулы (§4.2, §8.2–8.4), парсеры профилей, валидация путей | `tests/aether/test_grounding_*.py` |
| Property | Инварианты I-1…I-7 (Hypothesis-подобные проверки на `pytest` без новых зависимостей — собственные генераторы) | `tests/aether/` |
| Golden | Вывод индексатора на корпусе и на `src/` (с допуском на изменение `src/` — golden хранит структуру, обновляется осознанно) | `tests/aether/corpus/expected/` |
| Контракт Reverse | Схемы вывода каждого профиля против реальных образцов `reverse <cmd> --json` | `tests/reverse/` |
| Fault injection | Таймаут, битый JSON, выход за 1 МиБ, отсутствие `node`, отказ песочницы | `tests/aether/` |
| Вложенная структура | Рекурсивный обход, `../`-импорты, `index.ts`, одноимённые файлы в разных каталогах, симлинк-цикл, пути с `..`, матчер `**`, защищённые префиксы на вложенных путях | `tests/aether/` + временные фикстуры |
| Интеграционный | Мини-прогон `index → measure --plan → coverage` на корпусе в Actions | `aether_ci.yml` |
| Seeded regression | Умышленная деградация сценария корпуса (+25 %) должна быть обнаружена | `aether_measure.yml` (ручной режим) |
| Мутационный | Критические формулы (уверенность, потолок E0, инварианты) | расширение Stryker не требуется; мини-проверка мутаций вручную на Python-уровне |

---

## 12. Критерии успеха этапа (KPI)

| ID | Показатель | Цель на выходе этапа |
|---|---|---|
| K-1 | Покрытие индексатором | 100 % файлов `src/**/*.ts` (на любой глубине) — узлы с E1-доказательством; одноимённые файлы в разных каталогах — разные узлы |
| K-2 | `reverse_mastery` (по определению §8.4) | ≥ 0.60 |
| K-3 | `allowlist_mastery` | ≥ 0.90 |
| K-4 | Происхождение рёбер | 100 % рёбер (кроме `hypothesis`) имеют `evidence_ids`; 0 рёбер с `confidence > 0.5` без доказательства ≥ E1 |
| K-5 | Воспроизводимость | 100 % совпадений структурных дайджестов на двух запусках одного коммита |
| K-6 | Шум метрик | ≥ 5 из 6 perf-метрик имеют CV ≤ 10 % на раннере; остальные корректно помечены `noisy` |
| K-7 | Детектор регрессий | Обнаружение ≥ 95 %, ложные срабатывания ≤ 5 % |
| K-8 | Нагрузка | Пульс +≤ 5 с; один `measure --plan` verification iteration ≤ 20 мин |
| K-9 | Рост репозитория | `memory.db` + граф ≤ 10 МиБ; рост ≤ 1 МиБ на 1 000 завершённых workload iterations |
| K-10 | Устойчивость | 9/9 зарегистрированных G7 retention/recovery scenario iterations пройдены; все сбои и восстановления зафиксированы в Safety Ledger |
| K-11 | Критик | Любая гипотеза без свежей базы отклоняется (100 % на тестовом наборе) |

---

## 13. Риски

| ID | Риск | Вероятность | Влияние | Мера |
|---|---|---|---|---|
| RK-1 | Шум раннеров GitHub делает perf-метрики бесполезными | Высокая | Высокое | Чередование, ≥ 7 прогонов, `noisy`, ориентация на метрики корректности; серия нулевых запусков до утверждения порогов |
| RK-2 | Рост git-хранилища (БД/граф) | Средняя | Среднее | §5.4: сводки вместо сырья, ретенция, шардирование |
| RK-3 | Индексатор регулярными выражениями пропускает конструкции | Средняя | Среднее | Явные `limitations`, golden-тесты, потолок уверенности 0.8 для E1 |
| RK-4 | Прокси-метрика (Goodhart): правки подгоняются под корпус | Средняя | Высокое | Корпус и метрики в защищённой зоне; метрики корректности — обязательное условие гейта; ротация корпуса — отдельным осознанным коммитом с обновлением golden и записью в журнал решений |
| RK-5 | Prompt-injection через вывод Reverse | Низкая | Высокое | §6.2 п. 6; тест GR-19 |
| RK-6 | Конфликты записи состояния при параллельных job-ах | Средняя | Среднее | Одна группа concurrency, повтор rebase, идемпотентные операции |
| RK-7 | Сигнатуры CLI не совпадают с предположениями | Средняя | Низкое | Фаза G0: golden-образцы и подтверждение; профили отмечены «уточнить» |
| RK-8 | Правки защищённых путей внешним ассистентом ломают гарантии (подтверждений и PR нет) | Низкая | Высокое | Программные барьеры: тесты «нет самомодификации», структурные проверки в `structure`-workflow, инварианты I-1…I-7 в CI; мелкие коммиты; немедленный fix-forward/revert |
| RK-9 | Нет предмерджевой проверки: красный коммит попадает прямо в `main` | Средняя | Среднее | Правила §2.1: атомарные коммиты, режимы «выкл/тень» по умолчанию, обратно совместимые миграции, fix-forward или revert; `AI-DEBUG-SUMMARY` как источник диагностики |
| RK-10 | Дрейф документации (в README уже устаревшая версия 2.0.19, а описания процесса — владелец с планшета, ZIP-фолбэк, плоская структура — не соответствуют текущей практике) | Высокая | Низкое | GR-20, чеклист синхронизации в каждой фазе, G0-09 |
| RK-11 | Инструменты репозитория ломаются на первом вложенном файле (плоские `include`, глобы, правила структуры) | Высокая | Среднее | G0-10: сначала обратно совместимое обновление инструментов и зелёный запуск на плоской раскладке, затем разрешение вложенных файлов; тест-фикстуры вложенной структуры |
| RK-12 | Неоднозначная семантика глобов путей (в `fnmatch` символ `*` пересекает `/`) даёт неожиданную проходимость allowlist | Средняя | Высокое | GR-21: явный матчер с `**`; негативные тесты (`..`, симлинки, регистр, двойные разделители); защищённые префиксы проверяются первыми |

---

## 14. Открытые вопросы (решаются на G0)

| # | Вопрос | Предварительное решение |
|---|---|---|
| Q-1 | Есть ли у CLI Reverse способ выгрузить/сослаться на hash-chained evidence (сейчас известно про MCP research sessions) | Решено в G0-03: отдельного CLI-интерфейса нет; MCP предоставляет `get_research_session`, `verify_evidence_integrity` и ресурс `reverse://…/sessions`. Aether хранит `external_ref` на `session_id`/`evidence_id` и hash; класс доказательства не повышается без проверки цепочки |
| Q-2 | Точные сигнатуры и схемы вывода `hotspots`, `compare`, `fixtures` | Снять `--help` и образцы в CI на G0; профили без подтверждения не включаются |
| Q-3 | Достаточно ли `REVERSE_COMMAND_ALLOWLIST` для запуска сценариев корпуса внутри песочницы | Проверить на G4; запасной вариант — внешний таймер сценариев в песочнице без `benchmark` |
| Q-4 | Нужно ли измерять `npm run build`/`test` (M-01, M-02) тем же мостом | Это команды не Reverse; выполняются песочницей как отдельный профиль `external_build`, помечены классом E2 |
| Q-5 | Как выбирать dispatch/event triggers с учётом Actions minutes и квот | Репозиторий публичный; при ограничении — переход на выборочные профили |
| Q-6 | Нужна ли отдельная метка версии схемы графа в отчётах владельцу | Да, `schema_version` показывается в `/coverage` |
| Q-7 | Какие инструменты и конфигурации предполагают плоский `src/` | Известно по архиву: `tsconfig.json` (`include: src/*.ts`, `rootDir: src`), `knip.json` и `biome.json` (`src/*.ts`), `tests/check-structure.mjs` (правило глубины и проверка «импорт не покидает плоский `src/`»), `aether/skills/repo_inspector.py` (`glob("*.ts")`), `aether/core/critic.py` (`fnmatch`), `allowed_evolution_paths`; `.jscpd.json` обходит `src` рекурсивно. Прямых обращений в `size-gate`, `quality-static`, `format-check`, `mcp-docs` беглый поиск не нашёл — подтвердить на G0 (G0-11) |
| Q-8 | Как Reverse (`source`, `binary`) обходит вложенные каталоги и разрешает `../`-импорты | Снять образцы на вложенной фикстуре на G0; если обход нерекурсивный — записать как ограничение профиля, а не обходить собственным кодом |

---

## 15. Определение готовности этапа (Definition of Done)

Этап считается завершённым, когда одновременно выполнено:

1. Все требования GR-01…GR-20 со статусом MUST закрыты, SHOULD закрыты или явно перенесены с причиной.
2. KPI K-1…K-11 достигнуты и подтверждены запусками Actions с записанными идентификаторами (по стандарту репозитория: ссылка на run ID в `ROADMAP.md`).
3. G7 manifest подтверждает 9/9 обязательных retention/recovery scenario iterations; каждая имеет уникальные run/iteration IDs, source SHA, evidence digest, независимый Critic и проверенную подпись.
4. Документы синхронизированы: `README.md`, `docs/ROADMAP.md` (статус и версия), `docs/ARCHITECTURE.md` («planned» → «implemented»), `docs/CAPABILITIES.md`, `docs/AETHER_*`, `AGENTS.md` (§2, §3, §3.0), `docs/GITHUB.md`, `CHANGELOG.md`; версии согласованы в `package.json`, `package-lock.json`, `src/core-version.ts`, `server.json`.
5. `evolution_enabled` остаётся `false`. Решение о подключении гейта §7.2 к конвейеру эволюции принимается отдельно, после этапа, вместе с выполнением оставшихся условий R-21 (провальный дрил отката в одноразовом репозитории и пробный кандидат от модели).
6. Явный отчёт о границах: что измерено, на каком хосте, какие метрики помечены `noisy`, какие ограничения индексатора известны.

---

## 16. История изменений документа

| Версия | Дата | Изменения |
|---|---|---|
| 1.0 | 2026-12-07 | Первая редакция |
| 1.1 | 2026-12-07 | Добавлен §2.1: изменения вносят ИИ-ассистенты прямыми коммитами в `main` через коннекторы/плагины (без веток, PR, ZIP и дополнительных подтверждений), владелец файлы не копирует; следствия для проектирования (атомарные коммиты, «выкл/тень» по умолчанию, обратная совместимость, fix-forward/revert). Разрешены любые вложенные каталоги: рекурсивный индексатор `src/**/*.ts`, узлы по полному пути, явная семантика `**` в Critic, раскладка §3.2, новые требования GR-21/GR-22, риски RK-11/RK-12, вопросы Q-7/Q-8, обновлены K-1, NR-05, GR-04, GR-20, RK-4, RK-8…RK-10, корпус §6.4, тестовая стратегия §11 |

| 1.2 | 2026-12-07 | G0-01 реальные CLI-образцы; G0-03 Q-1 разрешён через MCP-only hash-chained sessions; G0-06 зафиксированы веса/пороги/corpus/retention; G0-08 уточнён allowlist профилей: hotspots и generic fixtures исключены, benchmark/validate имеют точные argv и sandbox-only режим. |


**3.1.5 owner-command dispatch fix.** Explicit slash commands (`/ledger`, `/graph`, `/sleep`, `/experiment`, `/status`) now take precedence over the CLI's default `--mode status`. This is required for authenticated `/ledger resolve` to reach the owner-authorization gate rather than falling through to the status response. Exact-SHA verification pending.


**G5-11 prediction ledger (schema v3, 3.1.6; exact-SHA CI pending).** `prediction_records` stores a forecast before a measurement begins, its source fingerprint and noise model, then the observed value, normalized error and evidence references. Records are immutable in their prediction fields; only outcome fields are resolved. Repeated targets are novelty-decayed, and surprise is not evidence.


**G5-12 goal registry (schema v4, 3.1.7; exact-SHA CI pending).** `goal_records` stores typed Owner/System/Development/Research goals, parent links, evidence references, expected value, uncertainty, budget, safe method, stop condition and status. Research Goals are proposal-only; even owner approval does not set `execution_authorized`.


**G6-09 Reflexion contract (3.1.8, exact-SHA CI pending).** Reflexion records are stored as `reflexion@1` entries in the reflection ledger. They include prediction, observed result, cause hypothesis, cause uncertainty, lesson, applicability, E1+ evidence references, outcome and expiry. Critic reuse requires matching target and metric, active/unexpired status, evidence and uncertainty ≤0.5; open contradictions block approval.
