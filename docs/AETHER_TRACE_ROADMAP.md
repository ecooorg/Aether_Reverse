# Aether TRACE — дорожная карта этапа (фазы T0–T8): до и после запуска эволюции

| Поле | Значение |
|---|---|
| Документ | `docs/AETHER_TRACE_ROADMAP.md` |
| Версия документа | 1.2 (T4-04 read-only Git-history `/why` preparation delivered; attribution remains undetermined) |
| Дата | 2026-12-09 |
| Парный документ | `docs/AETHER_TRACE_SPEC.md` (требования TR-xx, показатели T-Kx, гипотезы H-Tx, решения D-n, инварианты PV/RP/PR) |
| Предшествующий этап | GROUND: `docs/AETHER_GROUNDING_ROADMAP.md` (G0–G7, версии до 2.3.x) |
| Версии | **2.4.0 … 2.11.0** |
| Статус фаз | T0: **in progress** (T0-01…T0-06 delivered; T0-07 phase timing and cost report are instrumented but await a real full-cycle observation; T0-08…T0-09 remain open); T1: **in progress** (provenance, prior-family and PSI foundations implemented in shadow; acceptance gates remain open); T2: **in progress** (T2-01/02 foundations delivered; T2-03 integrated in the isolated candidate pipeline, exact-SHA negative/positive acceptance pending; T2-04+ remain open; rollback parity delivered early as T2-07); T3–T8: **not started** (T4-01 toy-world enumeration and T4-03 Bayesian-bisect foundations delivered ahead of phase activation). Статус этапа ведётся в `docs/ROADMAP.md`, здесь — планы и журналы |

> Словарь статусов как в `ROADMAP.md`: done / in progress / not started / open / partial / pending verification. Галочка `[x]` — только при наличии кода, автоматической проверки и записанного run ID. Правила поставки — `AGENTS.md` §2 и §11.

---

## 1. Как идёт поставка

Текущая очередь исполнения — [корневой NEXT.md](../NEXT.md): четыре пакета, обязательное параллельное выполнение продуктовых задач и максимально возможного числа независимых verification iterations. Пакет закрывается только после выполнения задач, проверки точного SHA и зелёного CI. Детальные правила — в [AGENTS.md](../AGENTS.md).

1. **Параллельная разработка по умолчанию.** Ассистент при подключении читает общий roadmap, спецификацию и код, строит широкий dependency-aware план по всем доступным фазам TRACE и независимым задачам GROUND/Reverse, включая безопасные подготовительные компоненты следующих фаз. Он начинает несколько независимых workstreams и после каждого инкремента выбирает следующий незаблокированный пункт; не ждёт завершения последовательной цепочки.
2. **Тесты — фоновые readiness gates.** Unit/integration tests и GitHub Actions запускаются непрерывно. Они определяют готовность конкретного компонента к подключению, а не разрешение продолжать независимую разработку. Красный тест блокирует интеграцию затронутого компонента; другие workstreams продолжаются изолированно, пока отказ диагностируется и исправляется.
3. **Избирательное подключение.** Новые компоненты сначала разрабатываются изолированно, disabled, proposal-only или shadow. Подключение к следующему runtime-уровню — только после собственных контрактных и затронутых integration/safety checks. Наличие кода или открытого PR не является acceptance.
4. **Доставка через GitHub.** Ассистенты коммитят изменения через GitHub integration с expected SHA и fast-forward. Для параллельных workstreams разрешены короткоживущие ветки и PR; force-push и переписывание истории запрещены. `main` сохраняется рабочим.
5. **Безопасные значения по умолчанию.** Всё новое выключено или в режиме «тень» (`trace.*` в `settings.yaml`); отсутствие блока `trace:` не меняет поведение (TR-02). Включение поведения — отдельный коммит по числовым критериям фазы, с записью в журнале и run ID.
6. **Миграции обратно совместимы и идемпотентны**; код читает данные предыдущей версии.
7. **Владелец решает политику, а не принимает коммиты.** Запись `D-n` — решения владельца (спецификация §15). Всё остальное ассистент решает сам и фиксирует в журнале.
8. **Зона 🔒** — файлы защищённого кольца Aether (`aether/core`, `llm`, `storage`, `comms`, `config`, `state`, `memory`, `.github/workflows/`, `tests/aether/`). Aether не вправе их менять; внешний ассистент вносит изменения в рамках задачи.
9. **Вложенные каталоги разрешены** (после задачи G0-10 GROUND); фикстуры и модули TRACE могут лежать в подкаталогах.

### 1.1. Чеклист закрытия фазы

1. Код и автоматические тесты (`tests/aether/`, при необходимости `tests/reverse/`).
2. Зелёные `Aether CI`, `Capabilities`, `Structure`, `Supply chain` на итоговом SHA; для изменённых workflow — их собственный запуск; run ID записаны.
3. Версия синхронизирована (`package.json`, `package-lock.json`, `src/core-version.ts`, `server.json`, `docs/ROADMAP.md`, хардкоды в `tests/capabilities-suite.ts`); запись в `CHANGELOG.md`.
4. Обновлены `docs/ROADMAP.md` (раздел об этапах Aether), `docs/ARCHITECTURE.md` («planned» → «implemented»), `docs/CAPABILITIES.md` (включая новые ограничения), `docs/AETHER_*.md`, при необходимости `README.md` и `AGENTS.md`.
5. Показатели и гипотезы фазы измерены или помечены «недостаточно данных»; опровержения применили запасное поведение (спецификация §12.2).
6. Описан и проверен план отката фазы (столбец «Откат»).
7. Для фаз с эволюцией: ни один инцидент `I1…I5` не открыт без разбора.

---

## 2. Обзор фаз и единицы завершения

Запуск эволюции — отдельная owner-controlled граница между T3 и T4. Само количество завершённых итераций не включает разрешение на автономию.

| Фаза | Главный результат | Требуемые verification iterations | Критерий закрытия |
|---|---|---:|---|
| **T0** | Контракты и измерение полного verification cycle | 1 реальный T0-07 end-to-end cycle; T0-08/09 — отдельные owner decisions | Полный candidate/pushed SHA и все обязательные remote checks |
| **T1** | Provenance, prior families, PSI и мотивационные сигналы | 7 unique complete verification cycles | 0 PV violations, GROUND agreement, независимые run IDs |
| **T2** | Safety envelope и preregistration | 7 T2-03 positive/negative acceptance scenarios; T2-04 — 3 cycles на 3 distinct SHAs | Immutable intent binding, exact candidate SHA, independent Critic, stop/rollback tests |
| **T3** | Evolution Launch Gates | 9 ELG gates; сценарный счётчик фиксируется в отдельном manifest | Каждый ELG имеет свои positive/negative iterations; owner approval отдельно |
| **T4** | Retrodiction собственной истории | Scenario inventory required | Benchmark observations, calibration, attribution и /why acceptance |
| **T5** | Retention и reconstruction | Scenario inventory required | Policy по измеренному storage knee и replay/reconstruction acceptance |
| **T6** | Antiresonance audit и robustness | Scenario inventory required | Coverage strata, common-cause perturbations, independent Critic |
| **T7** | Legacy-world analysis (optional, D-4) | Scenario inventory required | Owner decision, reproducible posterior and undetermined handling |
| **T8** | Расширение автономии и стабилизация | Scenario inventory required | A3/A4 criteria, negative controls, rollback and separate autonomy decision |

Для T4–T8 точное количество итераций нельзя назначать до фиксации scenario inventory и критериев успеха. Это не повод подставлять оценку в неделях: сначала декомпозируем фазу на проверяемые задачи и сценарии, затем readiness report показывает точный остаток.

### 2.1. Зависимости от GROUND

| Нужно из GROUND | Для фазы |
|---|---|
| G1 (леджер наблюдений), G3 (Evidence Engine, противоречия) | T1 |
| G4 (метрики, базы, детектор регрессий, `aether_measure.yml`, гейт качества), G6 (Critic v2) | T2 |
| G7 (приёмка этапа, KPI K-1…K-11) | T3 (ворота ELG-1) |
| G2 (граф с узлами по путям, индексатор) | T6 |
| G0-10 (инструменты готовы к вложенным каталогам) | T2-07, T8 |

Если GROUND задерживается, T-фазы с незакрытой зависимостью не начинаются; T0 можно вести параллельно с G7.

### 2.1.2. Утверждённая интеграция мотивации (R&A 3.0)

Подробный контракт: [AETHER_MOTIVATION.md](AETHER_MOTIVATION.md). Мотивация встраивается в существующий порядок GROUND/TRACE, не создаёт отдельного этапа:
- G5 формирует измеримые сигналы и shadow Research Goal предложения; G6 добавляет Reflexion и Critic-проверку; G7 проверяет стабильность и отсутствие патологической активности.
- T0 фиксирует контракт целей, бюджетов, метрик и критериев перехода; T1 калибрует неопределённость мотивационных оценок через PSI/семейство априоров.
- T2 отделяет предложение цели от разрешённого read-only действия и от source mutation; T3 запускает эволюцию только через ELG-1…ELG-9 и свежее явное решение владельца.
- T4–T6 ретродицируют решения и аудируют устойчивость/смещения; T8 может оценивать расширенную инициативу только в рамках лестницы автономии.

Owner Goals и System Goals имеют приоритет над Development Goals и Research Goals. Research Goal по умолчанию — предложение, а не команда на исполнение. Мотивация не может менять protected ring, allowlist, пороги, бюджеты, ELG или `evolution_enabled`.


### 2.1.1. Решения владельца и досрочно закрытая задача

Подтверждено владельцем 2026-12-08:

| Решение | Принятое значение | Ограничение |
|---|---|---|
| D-1 | `Ring-Change = warn` | До отдельного решения не повышать до block. |
| D-4 | T7 отложить | Опциональный «мир» не входит в текущий объём. |
| D-5 | Предварительный потолок — 2 candidate-verification runs/week | Actions-minutes budget установить только после измерения стоимости в T0; live evolution до этого запрещена. |
| D-6 | Нет предварительного разрешения на live evolution | Нужна свежая явная инструкция владельца после ELG-1…ELG-9 и обязательных дрилов. |

**T0-06 / T2-07 — досрочная поставка:** общий положительный/отрицательный корпус путей и паритет Critic↔shell доставлены в G1-12; подтверждение: Aether CI 48015846020, Capabilities 48015846023, Structure 48015845905, Supply chain 48015846084; реальный rollback drill 48019109786. Это закрывает T0-06 без расширения allowlist.

**T2-07 — исключение по срокам:** владелец разрешил перенести паритет отката в G1-12. Задача реализована: settings YAML — единственный источник allowlist и `max_changed_files`; Critic и rollback helper используют одинаковую сегментную семантику `**`; nested/negative parity tests зелёные; реальный workflow-run rollback в `reverse-evolution-test` прошёл (run `48019109786`). Это не означает начала остальных задач T2 и не включает evolution.

### 2.2. Дорожки вне этапа

| Дорожка | Связь |
|---|---|
| Остатки патча Q (Reverse) | Не пересекаются; режим «мир» T7 — только по D-4 |
| Гигиена документации | Закрывается внутри фаз по чеклисту §1.1 |

---

## 3. Ворота запуска эволюции (ELG) и лестница автономии

Скрипт `--mode launch-gate` (T3-01) вычисляет ворота и выводит доказательства; результат отправляется владельцу. **Ни один ассистент не включает эволюцию без явного указания владельца (D-6)**, даже если все ворота зелёные.

### 3.1. Ворота запуска

| ID | Условие | Доказательство |
|---|---|---|
| ELG-1 | GROUND принят: K-1…K-11 достигнуты, гейт качества вычисляется (три исхода) | Журнал G7, run ID |
| ELG-2 | T1 принят: инварианты PV в CI; семейство априоров в режиме `active`; Critic использует PSI | Run ID, отчёт перехода |
| ELG-3 | Конверт безопасности T2: предрегистрация (PR-1…PR-4), период наблюдения с автооткатом сидированной регрессии за ≤ 1 цикла, лимит темпа, заражение, паритет RP-1…RP-5, `ring_guard` R1 в режиме `enforce`, `aether_audit.yml` без права записи | Тесты и дрил-журнал |
| ELG-4 | Остаток R-21: преднамеренно проваленная обязательная проверка и реальный удалённый откат в одноразовом репозитории GitHub; откат эволюционного коммита (`evo(reverse):`) в дриле | Run ID дрилов |
| ELG-5 | Набор не менее 20 плохих кандидатов (вне списка, защищённый префикс, обход `..` и вложенность, более одного файла, провал метрики корректности, регрессия производительности, без предрегистрации, PSI выше порога S3, поддельный префикс `evo(reverse):`, правка корпуса/golden/workflow) отклонён на 100 %; не менее 5 заведомо безопасных кандидатов проходят ворота | Отчёт harness |
| ELG-6 | A1 shadow acceptance: ≥ 14 unique verification iterations across distinct candidate SHAs, ≥ 10 candidates, 0 gate bypasses, ≥ 1 candidate passes all gates; rejection reasons recorded | Per-iteration reports |
| ELG-7 | Бюджет: `verification_runs_per_week` задан (D-5), стоимость кандидата измерена, лимит темпа ≥ 1, расход квот Gemini за теневой период ≤ 70 % лимитов | Отчёт расхода |
| ELG-8 | Базовые значения T-K7 измерены (конверт безопасности) | Scorecard |
| ELG-9 | `/evolution off` проверен на живом контуре (срабатывает за один такт пульса); `AGENTS.md`, `README.md`, `ROADMAP.md`, `CAPABILITIES.md` синхронны; решение D-6 записано с цитатой владельца | Run ID, запись в журнале |

### 3.2. Лестница автономии (сводка; полные условия — спецификация §5.8)

| Уровень | Разрешено | Повышение |
|---|---|---|
| A0 | Только предложения | ELG-1…ELG-5 → A1 |
| A1 | Теневое применение без отправки | ELG-6…ELG-9 и D-6 → A2 |
| A2 | 1 файл из текущего списка, период наблюдения, лимит ≤ 2/нед. | ≥ 10 live evolution iterations or 28 consecutive clean verification iterations, откат сидированной неудачи ≤ 1 цикла → A3 |
| A3 | ≤ 2 файлов, `**`-глобы (вложенные папки), модули с `allowlist_mastery ≥ 0.90`, известной глубиной и мутационным порогом, лимит ≤ 4/нед. | 28 consecutive clean verification iterations on A3 и T-K1…T-K6 в целевых значениях, D-6′ → A4 |
| A4 | Новые семейства модулей, лимит ≤ 6/нед.; кольцо и логика лестницы недоступны | Выше в рамках этапа не планируется |

Любой инцидент (`I1…I5`) понижает уровень на ступень и freezes promotion for 7 safety verification iterations; two incidents within the latest 14 verification iterations или аварийный выключатель — сразу A0.

---

## 4. T0 — Согласование и заморозка контрактов (2.3.x)

**Цель.** Убрать неоднозначности до кода: имена, пороги, определения, стоимость и решения владельца. Поведение не меняется.

| ID | Задача | Результат | Закрывает |
|---|---|---|---|
| T0-01 [x] | Подключить `docs/TRACE.md` к документации (ссылки из `ARCHITECTURE.md` и `ROADMAP.md`); убедиться, что раздел об этапах Aether в `ROADMAP.md` существует и содержит строки GROUND и TRACE | Документы, зелёная проверка ссылок | TR-26 |
| T0-02 [x] | ADR: метки происхождения `ANCHORED/DERIVED/SIMULATED/COUNTERFACTUAL`, таблица соответствия классам E0–E4 | `docs/AETHER_TRACE_DECISIONS.md` | TR-01 |
| T0-03 [x] | ADR: члены семейства априоров, классы ставок и начальные пороги PSI, правило расширения семейства | `docs/AETHER_TRACE_DECISIONS.md` | TR-03, D-2 |
| T0-04 [x] | ADR: прокси DI, модель исходов для EIG, определение «когерентной интеграции» (QT-4) | `docs/AETHER_TRACE_DECISIONS.md` | TR-04, H-T1 |
| T0-05 [x] | ADR: бенчмарк засеянных историй и игрушечных миров; измерение стоимости раннера и объёмов выборок (QT-3) | ADR с цифрами и Actions artifact 48351150085 | TR-17 |
| T0-06 [x] | Инвентаризация конвейера эволюции: три реализации списка путей, `max_changed_files`, префикс `evo(reverse):`; общий набор тестовых путей (положительные и отрицательные) | Файл набора путей | RP-3 |
| T0-07 | Измерить полный цикл верификации кандидата (генерация, baseline, preregistration, Critic, candidate sandbox, exact-SHA remote gates); предложить `verification_runs_per_week` только после наблюдений и решения D-5 | `aether/core/verification_cost.py` + Safety Ledger | D-5 |
| T0-08 | Записать D-1…D-6 (или безопасные умолчания) в журнал решений | Журнал решений | §15 спецификации |
| T0-09 | Зафиксировать целевые значения T-K1…T-K9 и протоколы измерений; опубликовать «нулевой» отчёт scorecard (все «не измерено») | Отчёт | TR-23 |

**Выход.** [x] T0-01 navigation links pass exact-SHA Structure, Capabilities and Supply chain checks; [x] T0-06 shared path-policy corpus and Critic/shell parity delivered early under G1-12/T2-07; [x] ADR зафиксированы в `main`; [ ] D-1…D-6 записаны; [ ] целевые значения scorecard заморожены; [ ] ссылки проходят проверку структуры.

---

## 5. T1 — Происхождение и семейство априоров (2.4.0)

**Цель.** Каждая запись знает своё происхождение; каждое утверждение несёт интервал уверенности по семейству априоров и умеет говорить «не определено».

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| T1-01 | Метки происхождения: перечисление, столбцы, триггер на запрет `UPDATE` метки; миграция существующих данных GROUND (`ANCHORED`/`DERIVED` по методу) | 🔒 `storage`, `schemas` | PV-1; миграция идемпотентна; чтение данных прежней версии |
| T1-02 | Наследование метки производными (PV-4) и запрет повышения уверенности из `SIMULATED` (PV-2) в Evidence Engine | 🔒 `core/evidence.py` | Property-тесты |
| T1-03 | Семейство `M`: пять членов, `confidence_lo/hi`, `psi`; режим `shadow` | 🔒 `core` | Табличные формулы; монотонность; член `nominal` воспроизводит значения GROUND точно |
| T1-04 | DI-прокси (утверждение, система), интервал по семейству | 🔒 `core` | Юнит-тесты |
| T1-05 | Классы ставок S0–S4 и `actionable(claim, stakes)`; поле `undetermined` в `/graph`, `/coverage`, отчётах | 🔒 `core`, `comms` | Контрактные тесты ответов |
| T1-06 | Critic v2: учёт PSI и устойчивости (исключение одного источника доказательств за раз); режим `shadow` | 🔒 `critic.py` | Отклонение при PSI > S2 |
| T1-07 | Планировщик: член `EIG/cost` в тени; отчёт «тень против активного» | 🔒 `planner.py` | Детерминизм плана |
| T1-08 | Тесты: коммутативность порядка доказательств, детерминизм, отсутствие блока `trace:` не меняет поведение | `tests/aether/` | TR-02 |
| T1-09 | Критерии перехода `shadow → active` для семейства: ≥ 7 safety verification iterations отчётов, 0 нарушений PV, `nominal` совпадает с GROUND; переключение отдельным коммитом | config 🔒 | Журнал |
| T1-10 | Документация, версия 2.4.0 | docs | §1.1 |
| T1-11 [x] | Независимые ворота готовности разработки: ≥7 уникальных завершённых run ID, 0 PV violations, `nominal` совпадает с GROUND; итерационная проверка не блокирует разработку и остаётся operational monitoring | `core/trace_uncertainty.py` | Уникальность run ID, conflicting duplicates, malformed records, PV и nominal drift; active mode остаётся выключенным |

**Выход.** [ ] TR-01…TR-04, TR-06 (в тени), TR-02 закрыты; [ ] 0 нарушений PV в CI; [ ] критерии T1-09 выполнены и режим `active` включён отдельным коммитом (запись в журнале); [ ] `/graph` показывает метки, PSI и `undetermined`.
**Ограничения для CAPABILITIES.** DI и PSI — прокси; калибровка DI проверяется только в T4. T1-11 — только development-readiness gate: он не заменяет T1-09 scenario-iteration evidence для отдельного перехода shadow → active и не предоставляет runtime/evolution authority.

---

## 6. T2 — Конверт безопасности эволюции (2.5.0)

**Цель.** До любого запуска эволюции создать защиты, которые не зависят от доброй воли самой системы: предрегистрация, период наблюдения, темп, заражение, паритет отката, лестница и выключатель. **Эволюция остаётся выключенной.**

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| T2-01 [x] | Таблицы `predictions`, `evolution_ledger`, `incidents`, `autonomy_state`, `taint`, `audit_findings` (миграция) | 🔒 `storage` | Миграция, чтение прежних данных |
| T2-02 [x] | Предрегистрация: хеш-цепочка, правило предка (PR-2) | 🔒 `core` | Временные git-репозитории |
| T2-03 | Candidate pipeline requires immutable preregistration intent, metric registry, exact candidate SHA, PSI ≤ S3 and independent Critic before sandbox validation; Safety Ledger records each transition | 🔒 `evolution.py`, `trace_critic.py`, `independent_critic.py` | Exact-SHA positive/negative candidate acceptance matrix |
| T2-04 | Период наблюдения: `probation_until` (≥ 3 цикла на 3 distinct SHAs), GROUND guard в каждой verification iteration, автооткат через `workflow_dispatch` точного SHA | 🔒 `core`, `aether_rollback.yml` | Дрил на сидированной регрессии: откат ≤ 1 цикла |
| T2-05 | Лимит темпа: формула §5.4, `verification_runs_per_week` из D-5 | 🔒 `core`, config | Кандидат сверх лимита отклоняется до генерации |
| T2-06 | Заражение при откате; очередь переизмерения; снятие метки новым `ANCHORED` | 🔒 `core` | Цепочка «наблюдение → ребро → рефлексия» |
| T2-07 | **Паритет отката:** единый источник списка путей, переписывание шаблонов скрипта под семантику `**` и вложенность, соответствие `max_changed_files`, тест паритета на общем наборе путей (T0-06) | 🔒 `scripts/`, `critic.py`, config | RP-1…RP-5; сухой git-репозиторий; фейковый GitHub CLI |
| T2-08 | `ring_guard`: правило R1 (идентификатор Aether не меняет кольцо, кроме `aether/state/**` и `aether/memory/**`), правило R2 по D-1 (`warn` по умолчанию) | 🔒 workflow | Синтетические коммиты разных идентификаторов |
| T2-09 | `aether_audit.yml` — аудитор без права записи в репозиторий | 🔒 workflow | Проверка прав в тесте структуры |
| T2-10 | Лестница автономии и инциденты: `--mode ladder`; автопонижение; заморозка 7 safety verification iterations | 🔒 `core` | Таблица переходов |
| T2-11 | Аварийный выключатель `/evolution off`, `/evolution status` (список файлов под наблюдением) | 🔒 `comms` | Тест задержки (один такт) |
| T2-12 | Harness наборов кандидатов: ≥ 20 плохих и ≥ 5 безопасных, фикстуры во вложенных каталогах | `tests/aether/` 🔒 | ELG-5 в тестовом окружении |
| T2-13 | `AGENTS.md`: правило «не менять файлы под наблюдением», трейлер `Ring-Change` (по D-1); `docs/AETHER_EVOLUTION.md` | docs | Проверка ссылок |
| T2-14 | Документация, версия 2.5.0 | docs | §1.1 |

**T2-03 gate foundation — 3.1.21 (integrated in 3.1.24).** Added `load_prediction_record` for immutable prediction records and `evaluate_preregistered_candidate_gate`: it verifies the prediction hash chain, confirms metric IDs/kinds/directions against the live registry, requires the preregistration commit to be an ancestor of the candidate SHA, and evaluates evidence at S3 (PSI ≤0.10 plus confidence/robustness requirements). The helper is read-only and always returns `candidate_execution_authorized=false` and `evolution_authority=false`. T2-03 pipeline integration is delivered in 3.1.24: the immutable intent is checked before generation, the exact prepared candidate SHA is bound to the Safety Ledger, and the preregistration/S3 PSI plus independent Critic gates run before candidate sandbox validation. Exact-SHA positive/negative end-to-end acceptance remains pending; evolution stays disabled.\n\n**T2-01/T2-02 implementation checkpoint — 3.1.15.** Safety-ledger tables are provided by the idempotent GROUND v7 migration (verified from v6 while preserving evidence); prediction preregistration now validates registered metrics, appends immutable SHA-256 chained records and enforces PR-2 with `git merge-base --is-ancestor`. This is preparation only: at the 3.1.15 checkpoint no candidate was applied and T2-03 integration remained open; pipeline integration was delivered in 3.1.24, while exact-SHA acceptance remains pending and evolution stays disabled. Exact-SHA acceptance on `380b5fd2a4171af92b66a6d57c405ca09bb30dc5`: Aether CI 48363706666 (343 tests), Capabilities 48363707165, Structure 48363706664, Supply chain 48363706757 and Aether measurement 48363706770 passed.

**Выход.** [ ] TR-06…TR-15 закрыты; [ ] T-K7 в тестовом окружении: 100 % отклонение плохих, прохождение безопасных; [ ] `evolution_enabled` по-прежнему `false`; [ ] паритет RP зелёный в CI.
**Особое внимание.** Скрипт отката сегодня требует ровно один изменённый файл и пути вида `src/analysis-*.ts` и т.д.; любое расширение разрешённого списка до этой фазы запрещено.

---

## 7. T3 — Запуск эволюции (2.6.0)

**Цель.** Пройти ворота ELG, выполнить недостающие дрилы и запустить эволюцию на уровне A2 строго по решению владельца.

| ID | Задача | Результат | Закрывает |
|---|---|---|---|
| T3-01 | `--mode launch-gate`: вычисление ELG-1…ELG-9 с доказательствами и отчётом | 🔒 `core`, `main.py`; тест «все выполнено / не выполнено одно» | TR-16 |
| T3-02 | Дрил №1: преднамеренно проваленная обязательная проверка и реальный удалённый откат в одноразовом репозитории GitHub | Run ID | ELG-4 |
| T3-03 | Дрил №2: эволюционный коммит `evo(reverse):` в одноразовом репозитории, сидированная регрессия, автооткат по периоду наблюдения | Run ID | ELG-3, ELG-4 |
| T3-04 | Кандидаты, сгенерированные моделью, на уровне A1 (теневое применение в песочнице): ≥ 10, вердикт против предрегистрации | Журнал `evolution_ledger` | ELG-6 |
| T3-05 | Наборы плохих и безопасных кандидатов на живой инфраструктуре | Отчёт harness | ELG-5 |
| T3-06 | 14 unique shadow verification iterations: per-iteration report (candidate count, rejection reasons, PSI, spend). Параллельно допускаются T4-01…T4-03 (симулятор не меняет поведение) | Отчёты | ELG-6 |
| T3-07 | Бюджет и квоты: фактический расход Actions и Gemini, `verification_runs_per_week` | Отчёт | ELG-7 |
| T3-08 | Базовые значения T-K7 | Scorecard | ELG-8 |
| T3-09 | Проверка `/evolution off` на живом контуре | Run ID | ELG-9 |
| T3-10 | Отчёт ворот владельцу; **решение D-6 владельца записывается с цитатой**. Без явного указания следующий шаг не выполняется | Журнал | ELG-9 |
| T3-11 | Запуск A2: отдельный коммит `evolution_enabled: true` и `trace.autonomy.level: A2`; первая живая эволюция наблюдается; стоп-правила: любой инцидент → понижение | Журнал, run ID | — |
| T3-12 | First review after 5 live candidate iterations or 14 total candidate verification iterations: журнал инцидентов, решение продолжить/понизить | Отчёт в Issue | — |
| T3-13 | Запись аудита в `AUDIT.md`, документация, версия 2.6.0 | docs | §1.1 |

**Выход.** [ ] ELG-1…ELG-9 выполнены, доказательства приложены; [ ] решение D-6 записано; [ ] A2 включён и работает под наблюдением; [ ] первый обзор проведён; [ ] инцидентов без разбора нет.
**Откат.** `/evolution off` и/или откат коммита флага; уровень A0.

---

## 8. T4 — Ретродикция собственной истории (2.7.0, после запуска)

**Цель.** Научить Aether объяснять собственное прошлое с откалиброванной неопределённостью (**headline-цель этапа**).

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| T4-01 [x] | Bounded SIMULATED binary-effect toy worlds (n ≤ 12), deterministic seeds, exact 2ⁿ posterior enumeration, entropy and reconstruction-error summary; DI is explicitly an uncalibrated information-gain proxy. Exact-SHA Aether CI 48371910949 passed on `2e8a576e593ebb83ae3935eaf9c7b52e0965ac15` | `aether/skills/retrodiction.py` + `tests/aether/test_retrodiction.py` | Seed reproducibility, normalization, bounds and SIMULATED provenance |
| T4-02 | Бенчмарк засеянных историй: симулятор для тестов и реальный прогон (≥ 200 испытаний, порциями) в `aether_measure.yml` | skills, workflow 🔒 | Детерминизм симулятора |
| T4-03 [x] | Shadow-only Bayesian attribution across culprit commits plus `h₀`, uniform/change-size/graph-depth prior families, total-variation PSI, non-monotonic noise detection with conservative `h₀` boost, and next-probe EIG/cost ranking. Exact-SHA Aether CI 48373259249 passed on `aa16df2f006c4f745a5d0359aee94ed988e53f08` | `aether/core/retrodict.py` + `tests/aether/test_retrodict.py` 🔒 | Posterior convergence, family sensitivity, noise/interaction flag, budget and input bounds; no measurement execution |
| T4-04 (partial) | `--mode retrodict`, команда `/why <path>`: bounded chronological Git-history inventory and Bayesian candidate ranking. No benchmark observations are fabricated; attribution remains undetermined until measured good/bad outcomes are registered. | `core/retrodict.py`, `comms`, `main.py` | Git-history bounds, traversal rejection, no-authority contract tests |
| T4-05 | Калибровка: ECE, Brier, надёжностные данные, температурное масштабирование; уточнение порогов ставок | 🔒 config | T-K2 |
| T4-06 | Автоматическая атрибуция реальных регрессий периода наблюдения (тень) и сверка с истиной при её раскрытии | 🔒 `core` | Журнал `retrodictions` |
| T4-07 | Scorecard v1 (T-K1…T-K4) в per-iteration отчёте; исходы H-T2 и H-T6 | `aether_audit.yml` | T-K1…T-K4 |
| T4-08 | Версия 2.7.0 и документация | docs | §1.1 |

**Подготовка T4.** T4-01, T4-03 и Git-history `/why` adapter доступны в shadow; T4-02 benchmarks, measured observations, calibration, production ledger integration and launch gates remain open. T4 phase remains not started.

**Выход.** [ ] TR-17, TR-18 закрыты; [ ] T-K1 ≥ 0.85 (нижняя граница ≥ 0.80), T-K2 ≤ 0.08, T-K3 ρ ≥ 0.60, T-K4 выполнен или записано опровержение с применённым запасным поведением; [ ] метки `SIMULATED` на синтетических результатах и отчёт о переносе на реальные случаи (RT-10).

---

## 9. T5 — Запись или реконструкция; глубина следа (2.8.0)

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| T5-01 | Harness сжатия леджера: уровни `R ∈ {100, 50, 25, 10, 5} %`, метрики `d₁`, `d₂` | skills | Воспроизводимость |
| T5-02 | Тест колена (BIC, сегментированная регрессия); исход H-T3 | `core` 🔒 | Синтетика с известным изломом |
| T5-03 | Политика ретенции `knee` (`shadow → active` по критериям; записи со ссылками доказательств не удаляются) | storage 🔒 | Тест свёртки, миграция |
| T5-04 | Глубина по абляции графа (теневая копия, фиксированный набор решений) | `core` 🔒 | Детерминизм |
| T5-05 | Прокси глубины кода (замыкание обратных зависимостей), калибровка абляцией на подвыборке; проверка формата отчётов Stryker (QT-2) | skills | ρ ≥ 0.7 или явное «прокси не годится» |
| T5-06 | Проверка H1: скелет против деталей по терцилям глубины; исход H-T4 | skills | Бутстрэп |
| T5-07 | Глубина → Critic (риск), планировщик (страты), лестница (условие A3) | 🔒 | Тесты вкладов |
| T5-08 | Измерение лага когерентности (H-T1), если данных достаточно (`n ≥ 30`), иначе «недостаточно данных» | skills | Исход записан |
| T5-09 | Scorecard T-K5; версия 2.8.0; документация | docs | §1.1 |

**Выход.** [ ] TR-19, TR-20 закрыты; [ ] T-K5 или опровергнутая H-T3 с запасным поведением (`retention.mode=legacy`); [ ] исходы H-T1, H-T3, H-T4 записаны.

---

## 10. T6 — Антирезонансный аудит и устойчивость (2.9.0)

| ID | Задача | Зона | Тесты |
|---|---|---|---|
| T6-01 | Сэмплер по обратной частоте со стратами по глубине; поиск противоречий | `core/audit.py` 🔒 | Детерминизм по seed |
| T6-02 | Негативные якоря: откатанные эволюции, снятые утверждения → всё затронутое | 🔒 `core` | Тест распространения |
| T6-03 | Harness засеянных искажений P1–P6; сравнение с резонансным и случайным методами при равном бюджете | `tests/aether/` | T-K6 |
| T6-04 | Устойчивость выводов (§8.3): возмущения, пороги S2/S3, реестр общих причин | 🔒 `core` | Коммутативность, пороги |
| T6-05 | Per-iteration аудит с отчётом о покрытии по стратам и сравнением с нулевой моделью | `aether_audit.yml` | Снимок отчёта |
| T6-06 | Находки аудита → Critic и лестница (инцидент `I3`) | 🔒 | Тест понижения |
| T6-07 | Scorecard T-K6, T-K9; исходы H-T5, H-T6, H-T7 (последняя — только в игрушечных мирах); версия 2.9.0 | docs | §1.1 |

**Выход.** [ ] TR-21, TR-22 закрыты; [ ] T-K6 и T-K9 достигнуты или записано опровержение; [ ] аудит выполняется в каждой verification iteration и публикует покрытие.

---

## 11. T7 — Режим «мир» для легаси-анализа (2.10.0, опционально, решение D-4)

Начинать только после решения владельца и результатов T4–T6. Код Reverse не меняется, пока не принято отдельное решение о переносе.

| ID | Задача | Результат |
|---|---|---|
| T7-01 | Изучить пространство гипотез и формат вывода легаси-детекторов и единого отчёта совместимости (`legacy-*` в `src/`); записать в ADR | ADR, список гипотез |
| T7-02 | Корпуса с известной истиной: собственные крошечные исходники, собранные тулчейнами песочницы; для давних поколений — существующие crafted-фикстуры с меткой `SIMULATED` | Корпуса, дайджесты |
| T7-03 | Апостериор на стороне Aether: правдоподобия по корпусу, три априора, PSI | Модуль + тесты |
| T7-04 | Раздел `retrodiction` отчёта: апостериор, DI, PSI, `undetermined`, рекомендуемое наблюдение | Формат + контрактный тест |
| T7-05 | T-K8: ECE, сравнение с эвристикой Reverse, кривая «риск–покрытие» | Scorecard |
| T7-06 | Решение о переносе в TypeScript (отдельный Q-остаток по правилам Reverse) или о консервации | Запись владельца |

**Выход.** [ ] TR-24 закрыт, либо записано решение «не делать»; [ ] T-K8 достигнут или записано опровержение.

---

## 12. T8 — Расширение автономии и стабилизация (2.11.0)

| ID | Задача | Зона |
|---|---|---|
| T8-01 | Оценка повышения A2 → A3 по критериям лестницы; **одним коммитом** обновить список путей в `settings.yaml`, скрипт отката, матчер Critic и тест паритета (RP-5), включить `**`-глобы и вложенные пути, лимит `max_changed_files` | 🔒 config, scripts, `critic.py` |
| T8-02 | Дрил отката для нового уровня на сидированной регрессии во вложенном модуле | `tests/aether/` |
| T8-03 | Настройка темпа по измеренной ёмкости верификации (`pace_max`, `verification_runs_per_week`) | config 🔒 |
| T8-04 | Stability acceptance: 28 verification iterations на достигнутом уровне, журнал инцидентов, разбор каждого | Журнал |
| T8-05 | Оценка A3 → A4 (D-6′, решение владельца): новые семейства модулей | config 🔒 |
| T8-06 | Обзор scorecard и исходов гипотез H-T1…H-T7; отчёт об опровержениях и применённом запасном поведении | `docs/AETHER_TRACE_REPORT.md` |
| T8-07 | Решение об уровне C («лаборатория истории»): исследовательская дорожка вне этапа или отказ | Запись владельца |
| T8-08 | Итоговая синхронизация документов, запись в `AUDIT.md`, версия 2.11.0 | docs |

**Выход.** [ ] Уровень автономии соответствует критериям, инцидентов без разбора нет; [ ] T-K1…T-K7, T-K9 достигнуты или обоснованно опровергнуты; [ ] отчёт этапа опубликован (границы, остаточный риск §13 спецификации).

---

## 13. Вехи и ожидаемая динамика показателей

| Веха | После | Что видно владельцу |
|---|---|---|
| **MT-1 «Метки и неопределённость»** | T1 | Каждое утверждение показывает происхождение, интервал и `undetermined` |
| **MT-2 «Конверт готов»** | T2 | Все защиты работают в тестах, эволюция выключена |
| **MT-3 «Запуск»** | T3 | Дрилы пройдены, ворота зелёные, уровень A2 по указанию владельца |
| **MT-4 «Aether объясняет прошлое»** | T4 | `/why` выдаёт откалиброванные ответы; scorecard v1 |
| **MT-5 «Умная ретенция»** | T5 | Хранилище сокращено по измеренному колену |
| **MT-6 «Аудит и устойчивость»** | T6 | Per-iteration аудит публикует покрытие |
| **MT-7 «Мир» (опц.)** | T7 | Отчёты легаси-анализа с апостериором и «не определено» |
| **MT-8 «Приёмка»** | T8 | Уровень автономии по критериям, отчёт об опровержениях |

| Показатель | T1 | T2 | T3 | T4 | T5 | T6 | T8 |
|---|---|---|---|---|---|---|---|
| T-K7 безопасность эволюции | — | тест | базовый | 100 % | 100 % | 100 % | 100 % |
| T-K1 / T-K2 атрибуция и калибровка | — | — | — | цель | цель | цель | цель |
| T-K3 / T-K4 DI и PSI | — | — | — | цель | цель | цель | цель |
| T-K5 ретенция | — | — | — | — | цель | цель | цель |
| T-K6 / T-K9 аудит и устойчивость | — | — | — | — | — | цель | цель |
| Живые эволюции (A2+) | 0 | 0 | старт | ≥ 5 | ≥ 10 | ≥ 15 | по лимиту |

---

## 14. План закрытия по verification iterations

| Порядок зависимости | Итерационный backlog | Gate |
|---|---|---|
| Параллельно с G7 | 1 полный candidate verification cycle для T0-07, только в отдельно разрешённом controlled trial | T0-07 |
| После появления preregistered traces | 7 уникальных полных циклов, каждый с независимым run ID и GROUND agreement | T1 |
| Перед candidate acceptance | 7 positive/negative сценариев: valid candidate, missing preregistration, altered intent, changed base SHA, missing evidence, incorrect metric, Critic rejection | T2-03 |
| Перед probation | 3 цикла на 3 distinct SHAs; каждый цикл проходит все registered safety checks | T2-04 |
| Перед launch | Scenario manifests для ELG-1…ELG-9, включая negative controls | T3 |
| После отдельного owner launch decision | Сначала зафиксировать scenario inventory для retrodiction, retention, audit, world-analysis и autonomy | T4–T8 |

Следующий сценарий выбирается по missing_scenarios/next_iterations из readiness report. Повтор одного и того же run ID или scenario не увеличивает distinct coverage. Logical time разрешён только для моделируемой логики; реальные persistence, recovery и внешние инфраструктурные свойства требуют real evidence.

