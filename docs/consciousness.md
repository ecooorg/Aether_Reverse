
Архитектуры сознания и активного вывода

• infer-actively/pymdp — главная Python-библиотека для симуляции активного вывода (Active Inference) на базе принципа свободной энергии Карла Фристона. Позволяет создавать агентов, которые сами минимизируют неопределенность, строят внутренние модели мира и балансируют между любопытством (эпистемической ценностью) и достижением целей. [1] (https://github.com/infer-actively/pymdp), [2] (https://activeinference.institute/active-inference/computational/), [3] (https://www.youtube.com/watch?v=skf3sOM-7WI)
• venturaEffect/the_consciousness_ai — экспериментальная реализация теории глобального рабочего пространства (Global Neuronal Workspace). В архитектуре разные сенсорные и когнитивные потоки конкурируют за доступ к единому «рабочему пространству» (информационному бутылочному горлышку), после чего победивший сигнал транслируется всей системе. [1] (https://github.com/venturaEffect/the_consciousness_ai)
• consciousness-lab.github.io (CTM-AI) — открытая архитектура на основе теории «Сознательной машины Тьюринга». Вместо одной монолитной LLM здесь параллельно работают десятки специализированных модулей (память, инструменты, восприятие), конкурирующих за право поместить свой блок данных в глобальное пространство. [1] (https://consciousness-lab.github.io/)

Внутренняя мотивация и любопытство (Intrinsic Motivation)

• pathak22/noreward-rl — классическая реализация Intrinsic Curiosity Module (ICM), которая позволяет агентам обучаться в средах вообще без внешних наград. Система вознаграждает себя сама за ошибку предсказания (удивление), когда сталкивается с новыми или непонятными состояниями среды. [1] (https://github.com/mhngu23/Intrinsic-Reward-Motivati-Reinforcement-Learning-Re-Implementation), [2] (https://github.com/pathak22/noreward-rl), [3] (https://pathak22.github.io/noreward-rl/), [4] (https://arxiv.org/html/2501.11463v2)
• mhngu23/Intrinsic-Reward-Motivation-RL — сборник современных реализаций алгоритмов внутренней мотивации. Включает методы исследования на основе новизны (Count-Based Exploration, Episodic Curiosity), удивления (Random Network Distillation) и причинно-следственного влияния агента на среду (Causal Intrinsic Reward). [1] (https://github.com/mhngu23/Intrinsic-Reward-Motivati-Reinforcement-Learning-Re-Implementation)
• Iskandor/MotivationModels — библиотека на PyTorch, объединяющая стандартные RL-алгоритмы (PPO, A2C, DDPG) с модулями искусственной мотивации, основанной на накоплении знаний о мире. [1] (https://github.com/Iskandor/MotivationModels)

Инициатива, саморефлексия и проактивные агенты

• thunlp/ProactiveAgent — разработка исследователей Университета Цинхуа (ICLR 2025). Это LLM-агент, который отслеживает контекст действий пользователя (код, браузер, окна) и сам предугадывает задачи, предлагая помощь без явного запроса.
• reflectt/agent-autonomy-kit — фреймворк, превращающий реактивных ИИ-агентов в непрерывно работающих автономных исполнителей. Вместо ожидания промпта система использует циклы самопланирования и фонового прогресса по задачам.
• rtj1/reflexive-llm-agent — реализация паттерна Reflexion, при котором агент после каждого действия оценивает собственный результат, записывает выводы в долговременную память и корректирует будущую стратегию без участия человека. [1] (https://github.com/thunlp/ProactiveAgent), [2] (https://github.com/reflectt/agent-autonomy-kit), [3] (https://github.com/rtj1/reflexive-llm-agent)
