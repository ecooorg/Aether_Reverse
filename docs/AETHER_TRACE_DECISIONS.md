# Aether TRACE — решения T0 (зафиксированы ретроспективно)

| Поле | Значение |
|---|---|
| Документ | `docs/AETHER_TRACE_DECISIONS.md` |
| Статус | Технические решения T0 записаны по уже утверждённой спецификации и фактической реализации; решения владельца не подменяются |
| Дата фиксации | 2026-12-09 |
| Нормативные источники | `AETHER_TRACE_SPEC.md` §§3–4, 5, 15; `AETHER_TRACE_ROADMAP.md` §4 |

Этот ADR закрывает документальный разрыв: реализация TRACE T1 опережала фиксацию T0. Он не включает функции, не меняет пороги Critic, не меняет права доступа и не разрешает автономную эволюцию.

## T0-02 — происхождение доказательств

TRACE origin — отдельная ось от силы GROUND evidence class.

| TRACE origin | Смысл | GROUND class |
|---|---|---|
| `ANCHORED` | Внешнее измерение или вмешательство: Reverse, CI, sandbox | E2, E3, E4 |
| `DERIVED` | Детерминированный проверяемый вывод: индексирование, типизация, тестовый/статический анализ | E1 |
| `SIMULATED` | LLM-гипотеза, мысленная симуляция, синтетическая калибровка | E0 |
| `COUNTERFACTUAL` | Контрафактическое утверждение о системе | Нет прямого класса |

Реализация сохраняет имя поля `trace_origin` в таблице `evidence` и API-схемах. Термин `provenance` остаётся общим названием концепции и может использоваться в других сущностях (например, в записи ретродикции); он не является альтернативным именем этого столбца. Метка задаётся при создании и защищена SQLite-триггером от изменения.

Наследование: производное свидетельство не может быть надёжнее самого слабого родителя. `ANCHORED < DERIVED < SIMULATED < COUNTERFACTUAL` по убыванию доверия. `SIMULATED` и `COUNTERFACTUAL` не поднимают уверенность ребра выше 0.30.

## T0-03 — семейство априоров и PSI

Зафиксировано семейство `M = {nominal, conservative, correlated, no-model, logit-pool}`:

- `nominal`: noisy-OR с весами E0=0.15, E1=0.80, E2=0.60, E3=0.85, E4=0.90.
- `conservative`: те же веса ×0.75 (верхняя граница 0.90), freshness для устаревшего свидетельства 0.4, нижняя граница возраста 0.35.
- `correlated`: максимум индивидуального вклада `max(wᵢ·qᵢ)`; все свидетельства считаются зависимыми.
- `no-model`: nominal, но SIMULATED-вклад равен нулю.
- `logit-pool`: sigmoid суммы logit от clip(wᵢ·qᵢ, 0.01, 0.99).

PSI для бинарного утверждения — максимальная разность вероятностей между членами семейства; для атрибуции — максимальная полная вариация апостериорных распределений.

| Класс | Использование | Максимальный PSI |
|---|---|---:|
| S0 | Отчёт владельцу | 0.50 |
| S1 | Приоритет планировщика | 0.30 |
| S2 | Запись в граф с confidence > 0.5 / одобрение Critic | 0.15 |
| S3 | Применение кандидата эволюции | 0.10 |
| S4 | Защищённое кольцо, протокол и пороги | Автоматизация запрещена |

Превышение порога означает `undetermined` для соответствующего класса действия. Эти значения — начальные нормативные пороги из спецификации, а не эмпирически откалиброванные границы. Их пересмотр допускается только после калибровки T4; расширение семейства требует предложения ассистента и принятия владельцем по D-2.

## T0-04 — DI, EIG и когерентная интеграция

- Для отдельного бинарного утверждения DI-прокси: `H₂(cμ)`; в отчёте показывается интервал по всем μ.
- Для атрибуции DI-прокси: энтропия апостериора по кандидатам, нормированная на `log₂(n)`.
- Системный DI-прокси: доля утверждений с DI > 0.8 бита и средний PSI по классам ставок.
- EIG считается ожидаемым уменьшением бинарной энтропии с использованием чувствительности/специфичности из измеренных шумов GROUND; приоритет — `EIG / cost`. До прохождения T1 EIG только shadow-диагностика и не меняет порядок задач.
- «Когерентная интеграция» для H-T1: завершение периода наблюдения без заражения/инцидента, когда новая независимая anchored/derived информация объединена с существующим графом, а инварианты графа проходят. Само по себе отсутствие инцидента не считается доказательством причинной связи.

Все величины DI являются прокси, не оценкой истинной энтропии всей истории.

## T0-05 — seeded histories и стоимость

Подтверждён принцип: известная истина задаётся seed-фикстурами; синтетические истории маркируются SIMULATED; реальные измерения остаются отдельным слоем ANCHORED. Метрики, seed и критерии должны быть версионированы и защищены от кандидатов эволюции.

**Измерение на финальном code SHA 65ed56e1b1213ed16400522259a3a3aa52bf4b59.** Aether CI run `48351150085`, artifact `trace-t0-runner-cost-48351150085` (artifact ID `16307612641`):

| Показатель | Результат |
|---|---:|
| Runner | Linux x86_64, Python 3.12.16, 4 logical CPUs |
| Истории | 200 детерминированных SIMULATED историй |
| Игрушечный мир | 12 бинарных переменных, 4096 состояний, 24 наблюдения на историю |
| Общее время | 1.536868 s |
| Медиана на историю | 7.6532 ms |
| p95 на историю | 8.0365 ms |
| Линейная оценка для 1000 историй | 7.6843 s |
| Оценка с резервом 25% | 9.6054 s / 0.1601 runner-minutes |
| SHA-256 набора seed-результатов | `d5466bda997159c9a1e2f9f2360c91215d0e05e84947efb64fa05ffdeae0a979` |

Это измерение точного перебора для ограниченного синтетического workload, а не стоимость полного production retrodiction pipeline и не фактически списанные минуты биллинга Actions. T4-02 должен повторить измерение на реальном алгоритме ретродикции и проверить масштабирование порциями. Поэтому D-5 остаётся предварительным: потолок 2 candidate-verification runs/week сохраняется; бюджет полного verification cycle определяется отдельно в T0-07.\n\n## T0-07 — preliminary remote-gate cost baseline

**Exact-SHA measurement:** code SHA `2e8a576e593ebb83ae3935eaf9c7b52e0965ac15`, 2026-12-09. Raw GitHub job start/end durations were summed across the required Linux verification jobs; skipped matrix jobs are excluded.

| Gate | Run ID | Runner time |
|---|---:|---:|
| Aether CI (Reverse Node tests, Aether Python suite, Docker sandbox, preflight, T0-05 probe) | 48371910949 | 126 s |
| Capabilities + artifact job | 48371911163 | 81 s |
| Structure + artifact job | 48371911051 | 26 s |
| Supply chain + artifact job | 48371910987 | 43 s |
| Workflow-dispatch probe | 48372303434 | 4 s |
| **Total** | | **280 s / 4.67 runner-minutes** |

This is a measured lower-bound remote-gate baseline for one Linux code-verification cycle, not billed Actions minutes. It excludes the full OS × Node matrix, model-generated candidate creation, isolated baseline/candidate build-and-test comparison, production metric evaluation and rollback drill. Therefore T0-07 remains **open**; do not extrapolate this value into a full candidate-verification budget. The conservative limit of 2 candidate-verification runs/week remains unchanged until the full cycle is measured.

## Совместимость имён и данных

- `evidence.trace_origin` — неизменяемая метка происхождения; она добавляется миграцией GROUND v5 и является источником истины для evidence.
- `observations` остаются измерениями GROUND и не получают отдельную TRACE origin-колонку; origin определяется на создаваемом evidence.
- `retrodictions.provenance` — поле происхождения записи ретродикции, не эквивалентное колонке evidence.
- API/JSON-ответы сохраняют явное имя `trace_origin`; не вводить без миграции второй alias, который может разойтись с исходным полем.
- Новые схемы должны документировать обе оси: GROUND `class` и TRACE `trace_origin`.

## Итог T0

| Задача | Итог |
|---|---|
| T0-02 | Решение записано |
| T0-03 | Семейство и начальные PSI-пороги записаны; эмпирическая калибровка остаётся T4 |
| T0-04 | DI/EIG и определение когерентной интеграции записаны |
| T0-05 | Принцип корпуса и измерение стоимости раннера записаны; задача выполнена. Стоимость полного verification cycle остаётся отдельной задачей T0-07 |
| T0-07 | Измерен предварительный remote-gate baseline: 280 s / 4.67 runner-minutes; полный candidate verification cycle остаётся открытым; лимит 2 runs/week сохранён |

Фиксация ADR не закрывает T0 целиком: соответствие реализации и стоимость runner проверены/измерены для ограниченного синтетического workload; T0-07…T0-09, полная синхронизация scorecard и остальные acceptance criteria остаются открытыми. T0-05 не следует повторно считать незавершённой задачей. Никакой статус фазы не повышается только на основании этого документа.

## История изменений

| Дата | Изменение |
|---|---|
| 2026-12-09 | Ретроспективная фиксация T0-02…T0-05 по действующей спецификации; уточнены имена `trace_origin` и `provenance`. |


## Decision — evidence-based verification iterations

Readiness is expressed in unique completed verification iterations and remaining scenario tasks. Calendar elapsed time is not a development completion criterion. Logical-time simulation is accepted only for logic that can be simulated; real storage, restart, crash, backup and external-service behavior requires real infrastructure evidence. Every iteration binds a run ID, source SHA, evidence digest, independent Critic result and integrity proof. Owner authorization remains a separate control.
