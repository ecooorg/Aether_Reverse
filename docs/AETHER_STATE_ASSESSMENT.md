# Оценка состояния разработки Aether / Reverse

| Поле | Значение |
|---|---|
| Дата оценки | 2026-12-09 |
| Репозиторий | `ecooorg/reverse`, ветка `main`, версия **3.1.11** (HEAD `7fb1762`) |
| Тип работы | Только чтение и анализ; в репозиториях ничего не менялось |

## Итог

Состояние здоровое: проект движется быстро и дисциплинированно. Главные риски сейчас лежат в качестве данных и разрастании леджера, а не в безопасности эволюции.

## Что проверено

- Скачан `main` (версия 3.1.11); данные леджера и графа читались из нетронутой копии.
- Python: 284 теста проходят.
- Node: 193 теста, сборка, проверки структуры, формата, размера, линт, статический анализ и проверка документации MCP — всё зелёное.
- Не проверялось: история запусков Actions, рабочее состояние приватного `reverse-evolution-test`, содержимое CAPABILITIES, живая работа Gemini.

## Где проект сейчас

| Этап | Состояние |
|---|---|
| GROUND G0, G1 | закрыты |
| G2 | индексатор v2 работает: граф 162 узла и 390 рёбер, у каждого факта есть доказательство E1 |
| G3 | движок в режиме shadow, календарный период наблюдения только начат |
| G4 | принят условно (`PROVISIONALLY_ACCEPTED`), ежедневные замеры M-01…M-08 идут |
| G5, G6, G7 | реализованы в shadow (кодлеты, `/measure`, `/coverage`, телеметрия, сравнение запусков на одном SHA), активация закрыта настройками |
| TRACE T0/T1 | T1 в shadow: метки происхождения, семейство априоров, PSI, проверка «исключи один источник»; из T0 сделаны только T0-01 и T0-06 |
| T2 | вперёд вынесены паритет путей и реальный откат в `reverse-evolution-test` (run 48019109786) |
| Эволюция | выключена, `max_changed_files: 1` |

### Ранее найденное и уже исправленное

- `host_class`: 487 из 490 наблюдений имеют CI-класс (3 старые записи с `local`).
- Порядок шагов ночного сна: проверка приёмки выполняется после сохранения состояния.
- Паритет отката: скрипт берёт политику путей из настроек.

## Найденные дефекты

### 1. Тесты пишут в боевые файлы состояния

Прогон `pytest` меняет `aether/memory/knowledge_graph.json` и `memory.db` в рабочем дереве. При проверке граф из 162 узлов превратился в граф из 1 узла. В CI это безвредно, но ассистент, запустивший тесты в песочнице и закоммитивший дерево, может залить испорченное состояние.

**Исправление.**
- Автоматическая фикстура в `conftest.py`, перенаправляющая БД и граф во временный каталог.
- Тест, что хеши `aether/memory` и `aether/state` не меняются после прогона.
- Шаг `git diff --exit-code` для этих каталогов в CI.

### 2. Индексатор строит неполный граф

- **Рёбер `tested_by` ноль.** Все 110 импортов в тестах идут через `../dist/…`, а индексатор ищет `src`. Поэтому `reverse_mastery` и `allowlist_mastery` остаются нулём и не могут расти.
- **MCP-инструментов в графе один, и он ложный.** Узел `mcp_tool:reverse` — это имя сервера. Реальные 78 инструментов лежат в `src/mcp-tools-*.ts`, а индексатор читает только `mcp-server.ts`.
- **Метки времени пусты.** У всех узлов `last_verified` и `updated_at` равны `null`, поэтому «устаревание» в планировщике всегда 1.0 и не различает узлы. Уверенность всех рёбер 0.8, `sti` везде 0.0.

**Исправление.**
- Отображать `dist/x.js` в `src/x.ts` при разборе тестов.
- Сканировать `src/mcp-tools-*.ts` строгим шаблоном определения инструмента, исключив имя сервера.
- Добавить тесты с ожидаемыми значениями: число инструментов равно `docs/MCP.md`, `tested_by` больше нуля.
- Давность считать по меткам времени доказательств или в отдельной таблице, чтобы не нарушать идемпотентность графа.

### 3. Леджер растёт слишком быстро

За 1,5 суток накоплено 490 наблюдений и 936 доказательств, БД 1,2 МиБ. Цель по спецификации: рост не более 1 МиБ в неделю, потолок 8 МиБ. При текущем темпе предел будет достигнут примерно за неделю.

Причины:
- Сон и измерения запускаются на каждый push: за 25 минут в `main` ушло около 15 бот-коммитов, каждый заново записывает `memory.db`.
- Сжатие по дням не работает: таблица `daily_observation_summaries` пуста.
- В таблице рефлексий 144 записи; 26 из них телеметрические JSON-отчёты, а одна строка «Sleep consolidation indexed 130…» повторяется до 21 раза.

**Исправление.**
- Писать леджер только по расписанию и ручному запуску; push-запуски оставить как проверку без записи состояния.
- Вынести телеметрию из таблицы `reflections`.
- Включить сжатие и дедупликацию до накопления истории.
- При дальнейшем росте рассмотреть хранение леджера вне git.

### 4. Порядок работ опережает документы

T1 реализован, а решения T0 (формат меток, члены семейства априоров, пороги) нигде не записаны: файла `AETHER_TRACE_DECISIONS.md` нет. Колонка в БД называется `trace_origin`, в спецификации `provenance`.

**Исправление.** Записать решения задним числом и привести имена в соответствие.

### 5. Дрейф документов

- README всё ещё пишет «G1 в работе, G2–G7 не начаты» и «граф пуст».
- В `EXECUTION_STATE.md` версия 2.0.110 при фактической 3.1.11, устаревшие «следующие шаги» и литералы `

` в заголовке.
- В `docs/` лежат сырые диалоги с ИИ (`consciousness*.md`, `consciousness_opinion_2.md` на 32 КБ, `audit_aether.md`, `AETHER_MOTIVATION.md`). Ассистенты могут принять их за требования.
- `aether/aether_test.md` устарел.

**Исправление.**
- В README и `EXECUTION_STATE.md` оставить только ссылку на `ROADMAP.md` как источник статуса.
- Исследовательские заметки перенести в `docs/research/` с пометкой «ненормативно».
- Удалить `aether/aether_test.md`.

### 6. Шестичасовой дайджест читает приватный репозиторий чужим токеном

`aether_six_hourly_digest.yml` обращается к приватному `reverse-evolution-test` токеном этого репозитория. Скорее всего это даёт 404 каждые шесть часов, а сообщение об ошибке пишется в публичный Issue. Парсинг по заголовкам документов хрупок.

**Исправление.** Отдельный секрет или GitHub App с правом чтения либо удалить этот раздел.

## Что сделано хорошо

- У каждого шага есть run ID, неудачи не скрываются.
- Push-запуски не засчитываются как «ночи» (счётчик запусков по расписанию 0/3).
- Ускоренная приёмка идёт на изолированной копии леджера и явно пишет «календарный soak не отменён».
- Решение D-6 записано как «без разрешения заранее».
- Смена модели процесса (параллельная разработка, ветки и PR) отражена в CHANGELOG как одобренная владельцем.

## Рекомендуемый порядок действий

1. Дефекты 1–3 исправить до расширения G4–G7: они искажают данные для калибровки шума и драйверов.
2. Записать решения T0 задним числом (дефект 4), затем перейти к T2.
3. Исправить документы и дайджест (дефекты 5–6).
4. Календарь ускорить: G7 требует не менее 14 ночей по расписанию, теневой период T3 — 14 суток, soak T8 — 28. Запуск эволюции возможен не раньше конца января 2027 года, вероятнее в феврале. Это очень долго и непродуктивно. Необходимо отвязать расписание тестирова6ия и экспериментов от суток и календаря, а привязать к циклам и этапам разработки.

---

## Remediation tracking — 2026-12-09

Implementation was delivered as product increment **3.1.12** on branch `aether/assessment-remediation-2026-12` and merged to `main` as `655891acff672f6cf74dd319c33fbc29c47dfecb` via PR #55. The findings above remain the original baseline assessment; current remediation status is:

| Finding | Remediation | Status |
|---|---|---|
| 1. Tests mutate production state | Session-wide temporary DB/graph/workspace/drive paths, state-tree digest assertion, independent CI git-diff guard | Verified on exact PR head `5152d5218c0a67196419df96fb5edfdcbe16f807` |
| 2. Incomplete structural index | `indexer@3`: dist-to-src test import mapping, MCP registry extraction, E1-derived timestamps, live 78-tool/docs and tested_by coverage test | Implemented; exact-SHA CI pending |
| 3. Ledger growth and duplicate records | Existing v8 telemetry separation and scheduled compaction retained; schema v9 deduplicates old reflections and enforces unique outcome/content; push non-persistence regression guard | Implemented; exact-SHA CI pending |
| 4. TRACE T0 decisions and provenance naming | `AETHER_TRACE_DECISIONS.md` records T0-02…04 and explicitly distinguishes `trace_origin` from generic `provenance`; T0-05 runner-cost measurement remains open | Documentation delivered; verified on exact PR head `5152d5218c0a67196419df96fb5edfdcbe16f807` |
| 5. Documentation drift | README/ROADMAP alignment, single execution-status source, stage status reconciliation, research archive, changelog and version 3.1.12 | Implemented; verified on exact PR head `5152d5218c0a67196419df96fb5edfdcbe16f807` |
| 6. Private repository in six-hour digest | Digest now queries only `ecooorg/reverse`; private test repository references removed; YAML and boundary regression tests added | Implemented; digest pull-request validation passed |

**Verification:** Aether CI 48245442913 (299 passed), Capabilities 48245443155, Structure 48245442946, Supply chain 48245442969, digest PR validation 48245442932 — all passed on `5152d5218c0a67196419df96fb5edfdcbe16f807`; merged to `main` as `655891acff672f6cf74dd319c33fbc29c47dfecb`.

**Safety:** `evolution_enabled=false`; no protected-path, allowlist, Critic-threshold, autonomy-level or owner-policy changes were made.

