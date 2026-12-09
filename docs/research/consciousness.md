> **Ненормативный исследовательский материал.** Этот файл сохранён для исторического контекста. Он не является спецификацией, требованием, решением владельца или источником статуса. Нормативные контракты находятся в `docs/AETHER_MOTIVATION.md`, `docs/AETHER_TRACE_SPEC.md` и `docs/ROADMAP.md`.

# Исследовательские проекты: сознание, мотивация и автономные агенты

Этот файл — каталог девяти исследовательских источников, рассмотренных для Aether. Он не является спецификацией интеграции. Утверждённые архитектурные решения, границы и порядок внедрения находятся в [AETHER_MOTIVATION.md](../AETHER_MOTIVATION.md).

## Active Inference и архитектуры рабочего пространства

- [infer-actively/pymdp](https://github.com/infer-actively/pymdp) — Active Inference, belief updating, epistemic value. Для Aether: заимствовать идеи оценки информационной ценности; не подключать библиотеку/JAX как runtime на старте.
- [venturaEffect/the_consciousness_ai](https://github.com/venturaEffect/the_consciousness_ai) — экспериментальная реализация Global Workspace. Для Aether: сравнивать механизмы конкуренции за внимание с уже существующими Codelets/Global Workspace; не переносить архитектуру целиком.
- [CTM-AI](https://consciousness-lab.github.io/) — Conscious Turing Machine, множество специализированных процессов с конкуренцией за глобальное рабочее пространство. Для Aether: теоретический ориентир, не повод размножать подсистемы.

## Внутренняя мотивация и любопытство

- [pathak22/noreward-rl](https://github.com/pathak22/noreward-rl) — Intrinsic Curiosity Module: ошибка предсказания как сигнал новизны/удивления.
- [mhngu23/Intrinsic-Reward-Motivation-RL](https://github.com/mhngu23/Intrinsic-Reward-Motivati-Reinforcement-Learning-Re-Implementation) — подборка intrinsic reward идей: count-based exploration, episodic curiosity, RND, causal intrinsic reward.
- [Iskandor/MotivationModels](https://github.com/Iskandor/MotivationModels) — RL-агенты и модели мотивации; для Aether полезнее принцип взаимодействия драйвов, чем внедрение RL-стека.

## Саморефлексия, проактивность и долгосрочные задачи

- [Reflexion paper](https://arxiv.org/abs/2303.11366) и [rtj1/reflexive-llm-agent](https://github.com/rtj1/reflexive-llm-agent) — рефлексия по результатам действий и запись уроков в эпизодическую память.
- [thunlp/ProactiveAgent](https://github.com/thunlp/ProactiveAgent) — контекстная проактивность и предложение задач без явного запроса.
- [reflectt/agent-autonomy-kit](https://github.com/reflectt/agent-autonomy-kit) — долгосрочное планирование, возобновление и отслеживание прогресса.

## Правила использования источников

1. Берём принципы и проверяемые алгоритмические идеи, а не зависимости «по списку».
2. Не считаем репозитории проверенными компонентами или подтверждением научной состоятельности каждой реализации.
3. Любое заимствование кода требует отдельной проверки лицензии, безопасности, supply chain, поддержки и необходимости.
4. Мотивационные сигналы не заменяют доказательства и не дают разрешения на изменение кода.

**Утверждённая архитектура:** [AETHER_MOTIVATION.md](../AETHER_MOTIVATION.md).