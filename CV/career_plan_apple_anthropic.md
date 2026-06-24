# План: Apple / Anthropic — роли, вакансии, подготовка

_Кондрат Шмойлов · июнь 2026 · для роли уровня Senior/Staff+ в Developer Productivity, Platform или ML-Infra_

## TL;DR

Твой профиль (15+ лет, backend/platform, Python/Rust/Go, владение CI/CD и Docker, ML-observability, тимлид/EM в Yandex) попадает в категорию **Developer Productivity / Platform / ML-Infrastructure**, а не product-инжиниринг. Учитывая, что ты остаёшься в Швейцарии:

- **Apple Zurich (ML/RL Training Infrastructure, Cloud & Infra)** — лучший фит без переезда. Туда целься первым делом.
- **Anthropic** — фит по содержанию идеальный (DevProd/Platform), но эти роли в SF/London, office-first (~8% remote). Цюрихский офис Anthropic — это pre-training/multimodal research, не твой профиль. → Anthropic = вариант с релокацией в London, либо подача на research-infra с прицелом на переезд.
- Главный технический разрыв под Staff+ devprod — **monorepo / Bazel / remote build execution / Nix**. Закрывается одним публичным артефактом (твой 6-недельный роадмап).

---

## 1. Точные вакансии под профиль

### Apple — Zurich (приоритет №1, без релокации)

Офис в Цюрихе (~24 позиции) сфокусирован на Vision Lab, Generative AI, ML/RL-инфраструктуре. Релевантное тебе:

- **Senior ML / RL Training Infrastructure Engineer** — твой фит: ML-pipeline, observability, инфра под обучение. Прямое попадание опыта Lightly + Crowdhouse.
- **Software Engineer, Search / Algorithms** — backend at scale.
- **Senior Data Engineer, Zurich Vision Lab** — data pipelines (Snowflake/SQS опыт).

Смотреть: jobs.apple.com → фильтр Switzerland / Zurich. Медиана ICT4 в Цюрихе ≈ CHF 262k total comp; ICT5 (Staff) выше.

### Apple — US (если когда-нибудь передумаешь по релокации)

- **CI/CD Pipeline Team** — пайплайн для тысяч разработчиков. Идеальный devprod-фит.
- **Software Engineer, Test Infrastructure** — internal test infra + автоматизация.
- **Infrastructure / Cloud Services (iCloud)** — backend at scale.

### Anthropic (фит по сути идеальный; гео — главный барьер)

- **Staff+ Software Engineer, Developer Productivity** — London. Буквально под это сделано твоё резюме `kondrat_shmoylov_anthropic_devprod` и роадмап. Dev environments, observability, CI/CD. Требует релокации в UK (визу спонсируют).
- **Senior / Staff+ Software Engineer, Platform** — London/SF. Service mesh, deployment pipelines, shared libraries.
- **Zürich, CH** — открыты Research Engineer/Scientist, Pre-training и Production Model Post-Training. Это research-роли с ML-фоном — для тебя растяжка, не основная цель. Рассматривать только если хочешь пивот в ML-research.

Реальность: Anthropic в 2026 office-first, ~8% ролей remote (в основном senior). Из Швейцарии без переезда подходящих devprod-ролей у них фактически нет. → Anthropic = осознанное решение о переезде в London.

### Вывод по стратегии

1. **Подавайся в Apple Zurich сейчас** (ML/RL Training Infra, Data Eng) — это твой no-relocation путь в большую компанию.
2. **Anthropic London** — параллельно, если готов рассмотреть переезд в UK. Резюме и роадмап уже под это заточены.
3. Держи дверь в US открытой как опцию максимизации выбора.

---

## 2. Ревью твоего 6-недельного Bazel-роадмапа

Роадмап (`anthropic_devprod_skill_roadmap.md`) — сильный и правильный. Он закрывает именно тот gap (Bazel / remote exec / Nix / Buildkite / merge queue), которого нет в твоём реальном опыте, одним демонстрируемым артефактом. Оставляй его как есть, с тремя поправками под твою ситуацию:

- **Приоритизация под Apple, не только Anthropic.** Для Apple ML/RL Training Infra важнее не Bazel ради Bazel, а: воспроизводимость окружений (Nix/контейнеры — Week 2), CI at scale (Week 3), и метрики/observability пайплайна (твоя сильная сторона — усиль её в README). Bazel remote exec (Week 4) остаётся ценным, но для Apple это «приятный плюс», а для Anthropic DevProd — «verbatim из джоб-спека».
- **Подавайся после Week 2–3, не жди финиша.** Пайплайн интервью идёт неделями. В CV уже можно писать "currently building a public polyglot monorepo with Bazel remote execution, Nix, and Buildkite" со ссылкой на репо.
- **Сделай блог-пост (Week 6) обязательным, а не опциональным.** И Apple, и Anthropic ценят коммуникацию; пост = доказательство, что ты умеешь объяснять системные решения. Это же твоя STAR-история «внедряю стандарты».

Definition of done по неделям из роадмапа не трогаю — он адекватный.

---

## 3. Адаптация CV под роль

У тебя уже три версии (anthropic_devprod, snowflake, ibkr_java). База отличная. Правки:

**Под Apple Zurich (ML/RL Training Infra) — нужна новая версия:**

- Заголовок: `Senior Software Engineer · ML Infrastructure & Developer Productivity`.
- Подними наверх профиля Lightly-опыт: evaluation/monitoring workflows для production ML, dataset drift, model output consistency — это ядро ML training infra.
- Выдели Crowdhouse LLM-сервис (inference + SQS + Snowflake pipelines) как «ML data/infra at scale в регулируемой среде».
- Добавь строку про воспроизводимость окружений и контейнеры (твой Docker-ownership) — Apple infra это любит.
- Убери лишний фронтенд-вес (Yandex оставь как leadership + scale, но не как «Head of Front End» в заголовке).

**Под Anthropic DevProd — текущая версия почти готова, мелочи:**

- Добавь ссылку на репо-артефакт, как только появится Week-2 результат.
- В профиле усиль «multiplier effect»: ты не просто строил CI, а снимал трение у целых команд (это и есть их формулировка про developer productivity).
- Метрики наверх: «1s → 0.2s», «hundreds of millions of requests/day» — это твои самые сильные сигналы масштаба.

Скажи слово — соберу обе версии в docx в том же стиле, что и существующие.

---

## 4. План подготовки к интервью

Твой главный риск — не алгоритмы, а system design под infra/devprod и behavioral на уровень Staff+. Распределение усилий: 45% system design, 30% behavioral, 25% coding.

### System design (ядро для Staff+ infra)

Тренируй вслух, по 1 кейсу за сессию, с таймером 45 мин:

- Спроектируй CI для монорепо с тысячами билдов в день (affected-target detection, кэш, параллелизм).
- Спроектируй merge queue (батчинг, спекулятивные билды, откаты).
- Система карантина флаки-тестов (детект, изоляция, метрики).
- Под Apple ML: спроектируй infra для распределённого обучения модели (data pipeline, чекпоинты, observability, отказоустойчивость GPU-нод).
- Observability-платформа: метрики/логи/трейсы для сотен сервисов (твоя сильная сторона — сделай эталонным ответом).

Чтение: _Software Engineering at Google_ (Build Systems, Large-Scale Changes) — уже в роадмапе.

### Behavioral / leadership (половина оценки на Staff+)

Подготовь 6–8 STAR-историй (Situation–Task–Action–Result), по 2 мин каждая. Карта под твой опыт:

- **Масштаб / технический impact:** Yandex V8 SSR (1s→0.2s при сотнях млн запросов/день).
- **Работа через других / лидерство:** Yandex — построение и найм команд; Crowdhouse — повышение SWE→EM, фреймворки развития.
- **Incident response / надёжность:** Crowdhouse — регулируемый fintech, post-mortems, runbooks.
- **Внедрение стандартов с нуля:** твой повторяющийся паттерн (Nezasa TDD, Swisspeers Jest, Lightly code-quality standards).
- **Кросс-функциональная доставка:** Lightly Studio end-to-end через frontend/backend/ML.
- **Неудача / урок:** подготовь одну честную — обязательно спросят.

### Coding

Освежи, но не переусердствуй: алгоритмы среднего уровня (LeetCode medium), плюс практический раунд (для infra-ролей часто «напиши инструмент / распарси / построй небольшую систему», ближе к реальной работе). Твой `devx` CLI из роадмапа — хорошая разминка.

### Тайминг (предлагаемый)

- **Недели 1–3:** роадмап Week 1–3 + по 2 system design кейса в неделю + черновики STAR. Подача в Apple Zurich в конце недели 2–3.
- **Недели 4–6:** роадмап Week 4–6 + добить system design + отрепетировать behavioral вслух. Подача в Anthropic London (если решишь по релокации).
- **Во время пайплайна:** продолжай строить артефакт, обновляй CV ссылкой, repeat system design под конкретную команду.

---

## Источники

- [Anthropic Careers / Jobs](https://www.anthropic.com/careers/jobs) · [Greenhouse board](https://job-boards.greenhouse.io/anthropic)
- [Staff+ Software Engineer, Platform — Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5157847008)
- [Senior Software Engineer, Platform — Anthropic](https://job-boards.greenhouse.io/anthropic/jobs/5157844008)
- [Research Engineer / Scientist, Pre-training — Anthropic Zürich](https://job-boards.greenhouse.io/anthropic/jobs/5135168008)
- [Apple Jobs — Switzerland](https://jobs.apple.com/en-us/search?location=switzerland-CHEC) · [Zurich](https://jobs.apple.com/en-us/search?location=zurich-ZUR) · [Cloud & Infrastructure](https://jobs.apple.com/en-us/search?team=cloud-and-infrastructure-SFTWR-CLD)
- [Apple Software Engineer comp, Zurich — Levels.fyi](https://www.levels.fyi/companies/apple/salaries/software-engineer/levels/ict4/locations/greater-zurich-area)
- [Anthropic Infrastructure SWE interview guide — Exponent](https://www.tryexponent.com/guides/anthropic-infrastructure-software-engineer-interview)
