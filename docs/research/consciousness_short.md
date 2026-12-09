> **Ненормативный исследовательский материал.** Этот файл сохранён для исторического контекста. Он не является спецификацией, требованием, решением владельца или источником статуса. Нормативные контракты находятся в `docs/AETHER_MOTIVATION.md`, `docs/AETHER_TRACE_SPEC.md` и `docs/ROADMAP.md`.

# Внутренняя мотивация Aether — кратко

Утверждённая архитектура: [AETHER_MOTIVATION.md](../AETHER_MOTIVATION.md).

**Цель:** функциональная самомотивация и собственные долгосрочные Research Goals. Это инженерная цель, не утверждение о субъективном сознании.

**Берём лучшее из девяти источников:**
- pymdp — Active Inference и информационная ценность;
- ICM / noreward-rl — ошибка предсказания и удивление с учётом шума;
- Intrinsic-Reward-Motivation-RL — новизна, episodic curiosity, причинная мотивация;
- MotivationModels — взаимодействие драйвов;
- Reflexion — структурированные уроки из опыта;
- ProactiveAgent — проактивные предложения задач;
- agent-autonomy-kit — долгосрочные цели и возобновление задач;
- the_consciousness_ai — конкуренция за Global Workspace;
- CTM-AI — специализированные процессы и распределённое внимание.

**Интеграция:** GROUND G5–G7 (мотивационные сигналы, Reflexion, shadow evaluation), TRACE T0–T3 (контракты, неопределённость, safety envelope, launch gates); дальнейшая ретродикция и аудит — T4–T8.

Существующие Codelets, Global Workspace, Homeostasis, Hypergraph, Memory, Sleep Engine и Critic сохраняются. Внешние проекты не подключаются как runtime-зависимости без отдельного обоснования.

**Жёсткая граница:** мотивация может предлагать и ранжировать задачи, но не может менять правила безопасности или разрешать source evolution. Эволюция остаётся `evolution_enabled: false` до всех ELG-1…ELG-9 и свежего явного решения владельца.

Первоначальное мнение — [архив](consciousness_opinion.md); полный каталог — [consciousness.md](consciousness.md).