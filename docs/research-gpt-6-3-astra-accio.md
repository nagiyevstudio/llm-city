# Масштаб и происхождение GPT-6.3 Astra (11.12.2026)

*Дата: 13 декабря 2026. Метод: первоисточники прочитаны целиком и напрямую — launch-пост, карточка модели в API, прайс-страница, страница deprecations, системная карточка (PDF, 111 страниц), гайды `audio-understanding`, `tools-video-understanding`, `persistent-reasoning`, release notes ChatGPT и API, карточка модели в Amazon Bedrock; независимые замеры — Artificial Analysis (страницы 6.2 и 6.3 Astra) и OpenRouter (провайдеры, throughput/latency); пресса — Fortune, VentureBeat, Reuters, CNBC, the-decoder, MacRumors, The Information (через Techmeme/рефераты), Gizmodo, Quartz, llm-stats; инсайды и слухи — отдельным разделом. Все цитаты дословные. Метки: **[confirmed]** — первичный источник или ≥2 независимых совпадения; **[credible]** — один надёжный источник/репортаж; **[rumor]** — слух; **[infer]** — моя экстраполяция. OpenAI не публикует числа параметров — все оценки масштаба ниже являются выводом, а не измерением.*

## TL;DR — вердикты

| Вопрос брифа | Вердикт | Уверенность |
| --- | --- | --- |
| **1. Происхождение** | **Не новый претрейн.** Пост-тренинг/upgrade GPT-6.2 Astra на том же стволе + новые нативные аудио/видео-входы. Knowledge cutoff не сдвинут ни на день (May 18, 2026 у обеих моделей), между релизами 24 дня, официальных слов о lineage нет вообще, а сотрудники описывают релиз как быструю итерацию «в короткий срок» | линия — высокая; «те же самые веса базы» — средняя |
| **2. Масштаб** | Тот же класс: **[infer]** ~3.2T total (2.5–4.0T), ~160B active (110–200B). Сигналов на смену размера нет: цена та же, cutoff тот же, factual recall ниже, а единственный «числовой» сигнал (скорость декодирования) смешан с официально заявленной переделкой inference-стека | низкая |
| **3. Архитектура** | Внутри слоёв — публичных данных ноль. Снаружи добавлены два модуля: аудио-токенизатор (~10 токенов/с звука) и межкадровое сжатие для видео на базе существующего визуального энкодера. Отдельного «большого» видео-энкодера в API не видно: кадры приходят как обычные image-токены через агентный `video_read` | линия — средняя; числа — низкая |
| **4. Спеки** | Контекст 1 050 000 (922K in / 128K out), вход text+image+audio, видео — через инструмент, выход только text (аудиовыхода нет), cutoff 18.05.2026. «Persistent mode» — не свойство модели, а серверный режим Responses API с дедлайном 24 ч | высокая |
| **5. Замена** | В ChatGPT заменяет 6.2 Astra в пикере; в API 6.2 Astra **не объявлена deprecated** — даты отключения нет, но она убрана из списка флагманов и из Standard/Fast прайса (осталась в Ultrafast и Batch). GPT-6.3 Sol официально не анонсирован, 6.2 Sol остаётся «повседневной» моделью | высокая |

Главное: **это релиз не про масштаб, а про пост-тренинг и модальности.** Единственный формально измеримый сдвиг «железа» — скорость и токен-эффективность, и OpenAI сама объясняет его новым inference-стеком, а не размером. Поэтому честный ответ на вопрос брифа: размер, скорее всего, не менялся, и все числа ниже — перенос наших оценок 6.2 с понижением на один шаг.

---

## Сводная таблица

| Параметр | GPT-6.3 Astra | Основание и метка |
| --- | --- | --- |
| **Total params** | не раскрыт; **[infer]** ~3.2T, диапазон 2.5–4.0T (наследуется от 6.2) | Ни одного публичного числа нет [confirmed-отсутствие]. Логика: same cutoff + same context + same price + 24 дня → тот же ствол [infer] |
| **Dense / MoE** | MoE **[infer]** | Официально не сказано. Косвенно: сохранён 1M-контекст и цена при фронтир-качестве — как у 6.2; закрытый фронтир этого класса в 2026 — разреженный MoE [infer] |
| **Active params** | не раскрыт; **[infer]** ~160B, диапазон 110–200B | Декодирование по AA ускорилось в 1.4–1.5× (см. §2.3). Если это размер — active ≈120B; если стек — 180B. Взвешенно ~160B [infer] |
| **Слои** | н/д | Публичных данных нет ни по 6.2, ни по 6.3 [confirmed-отсутствие]. Если линия подтверждена — те же, что в брифе для 6.2 (1 dense + 111 MoE) [infer, не подтверждено] |
| **Эксперты (top-k)** | н/д | То же: цифры брифа (192, top-10) ничем не подтверждены [infer] |
| **Вне слоёв** | Аудио-токенизатор (нативный, ~10 ток./с); визуальный энкодер для кадров (≈404 токена на кадр 768×432) + модуль совместного кодирования кадров (`compression`); аудиовыхода и отдельного видео-энкодера в API нет | [confirmed] по токен-ставкам и `video_read`-контракту; размеры модулей — [infer] ~1–3B суммарно |
| **Контекст** | 1 050 000 (вход до 922 000, выход до 128 000) | [confirmed] карточка API; AA и OpenRouter показывают «1M/1.1M» — округление |
| **Модальности** | вход: text, image, audio; видео — через tool `video_read` (кадры+звук); выход: **только text** | [confirmed] карточка API + гайды |
| **Cutoff** | May 18, 2026 | [confirmed] карточка API; идентичен 6.2 Astra |
| **Уверенность** | спеки — высокая; архитектура — низкая | — |
| **Ключевые свидетельства** | [launch-пост](https://openai.com/index/introducing-gpt-6-3-astra/), [карточка API](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [системная карточка PDF](https://deploymentsafety.openai.com/gpt-6-3-astra/gpt-6-3-astra.pdf), [AA](https://artificialanalysis.ai/models/gpt-6-3-astra) | — |

### Статус прежних оценок (из брифа)

| Модель | Было в брифе | Что изменилось к 13.12.2026 |
| --- | --- | --- |
| GPT-6.2 Astra | ~3.2T / ~180B, 1 dense + 111 MoE, 192 (10) | Числа не подтверждены и не опровергнуты. **Статус: вытеснена из флагманов, но в API жива** (нет shutdown date). AA помечает её «deprecated» и бенчмаркает в 3 раза реже |
| GPT-6.3 Astra | — (новая строка) | **Не новый претрейн**; спеки подтверждены документами; масштаб наследуется от 6.2, central ~3.2T/~160B, уверенность низкая |
| GPT-6.2 Sol | ~1.2T / ~71B | Без изменений; остаётся рекомендованной «повседневной» моделью в model selection |
| GPT-6.1 Terra | ~480B / ~28B | Без изменений |
| GPT-6 Luna | ~145B / ~8B | Без изменений |

---

## 1. Происхождение: пост-тренинг 6.2, а не новый претрейн

### 1.1. Что говорят документы (и чего они не говорят)

1. **Cutoff не сдвинут.** `gpt-6.3-astra`: «May 18, 2026 knowledge cutoff» ([карточка](https://developers.openai.com/api/docs/models/gpt-6.3-astra)) **[confirmed]**. `gpt-6.2-astra`: ровно «May 18, 2026 knowledge cutoff» ([карточка](https://developers.openai.com/api/docs/models/gpt-6.2-astra)) **[confirmed]**. Это самый сильный единичный факт: cutoff задаётся претрейном, и у 6.3 он **не сдвинулся ни на день**, хотя между релизами 24 дня новых данных. Для сравнения: внутри поколения 6.2 cutoff'ы разные (Astra — 18.05, Sol — 01.06), то есть OpenAI технически способна ставить разные срезы, если ран другой.
2. **Формулировок о lineage нет ни одной.** Launch-пост ([openai.com](https://openai.com/index/introducing-gpt-6-3-astra/)) говорит только «our new flagship model for your hardest work» и «We trained GPT-6.3 Astra to be more helpful and better at working through obstacles» — это язык пост-трейнинга, а не «new base model» **[confirmed]**. Нет слов «built on», «based on», «adapted from», «new pretrain» — **[confirmed-отсутствие]**. Контраст с Google, которая пишет «adapted from Gemini 4 Carbon» прямо в карточке.
3. **Системная карточка шаблонная.** §1.1 «Model Data and Training» ([PDF](https://deploymentsafety.openai.com/gpt-6-3-astra/gpt-6-3-astra.pdf)): «Like OpenAI's other models, GPT-6.3 Astra was trained on diverse datasets that were processed and filtered to reduce the amount of personal information they contained» — ни чисел, ни данных о стадии, ни сравнения с 6.2 **[confirmed]**. Более того, там же: «For this family of models, we prioritized third-party evaluations of a more capable, representative model in the same model family» — 6.3 прямо описывается как член «family», и родство подразумевается, но не формулируется **[confirmed]**.
4. **Единственная официальная фраза о родстве — маркетинговая, и не от OpenAI.** Amazon Bedrock: «GPT-6.3 Astra is the next generation of GPT-6.2 Astra» ([AWS model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-3-astra.html)) **[credible]**. «Next generation» у AWS — это шаблон карточки, так что как свидетельство архитектуры она слабая, но как отражение официальной позиции — показательна.

### 1.2. Почему 24 дня исключают претрейн

- Релизы: **17.11.2026 → 11.12.2026, 24 дня** **[confirmed]**.
- Масштаб обучения предыдущего поколения: Epoch AI фиксирует у GPT-6 ~**9.4e26 FLOP** и «at least 100,000 GB200s in Abilene, Texas» ([Epoch, all_ai_models.csv](https://epoch.ai/data/all_ai_models.csv), поля `Training compute` / `Training compute notes`) **[credible — оценка Epoch]**. Фронтирный ран такого масштаба — это месяцы, а не три с половиной недели **[infer]**. Даже continued pretrain нового среза данных требует пересборки/прогрева и новой стадии SFT/RL; 24 дня на всё — на грани.
- Контекст прессы: Bloomberg (через Quartz/Slashdot) писал, что OpenAI «briefly halted training on its strongest models»; Fortune: «OpenAI said it did not race to release a new model owing to GPT-6.2's lackluster reception» **[credible]**. То есть релиз подавался как реакция на фидбэк, а не как новый ран.

### 1.3. Что говорят сотрудники (самое честное свидетельство)

- Mark Chen: «We heard your feedback on model usability and worked hard to deliver improvements in a **short period of time**. There's a lot more **low hanging fruit** here which unfortunately will have to wait for **the next one**!» ([@markchen90](https://x.com/markchen90/status/2131479469106004006)) **[credible]**.
- Sam Altman: «Please forgive us for the last model. We are so back»; отдельно — «Think how happy you'll be for **actual GPT-7**!» ([@sama](https://x.com/sama/status/2131470192236515461), [@sama](https://x.com/sama/status/2131471874437841004)) **[credible]**. Если бы 6.3 был новым претрейном, «actual GPT-7» как следующий большой шаг звучало бы странно.
- Thibault Sottiaux (head of ChatGPT/Codex) о причинах прироста: «significant advances in efficiency **across the infrastructure**. We got **new infrastructure**, [and a] **new stack online** for this as well. We continue to make **optimizations in the inference stack**, too» ([Fortune](https://fortune.com/2026/12/11/openai-launches-new-frontier-model-gpt-6-3-ceo-sam-altman-says-it-is-not/)) **[confirmed]**.

### 1.4. Контрдоводы (честно)

- **Новые модальности не появляются «сами».** Нативное аудио требует обучения аудио-токенизатора и адаптации входа трансформера; это стадия, близкая к continued pretrain, а не чистый SFT/RL. Поэтому точная формулировка вердикта — «пост-тренинг 6.2 **+ расширение модальностей**», а не «тот же чекпойнт с другим RL» **[infer]**.
- **Внутренние бенчмарки прыгнули сильнее публичных:** открытые математические задачи 41.9% (6.2 max) → 67.3% (6.3 max), KernelGen 1P v4 39.0% → 60.8% ([VentureBeat](https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode)) **[credible]**. Для 24 дней пост-трейнинга это много — но именно такой профиль даёт RL на длинном горизонте, и публичный AA-индекс вырос всего на 2 пункта (62 → 64) **[confirmed]**. Большой претрейн дал бы обратную картину: широкий рост общего интеллекта, а не точечный рост на целевых эвалах.
- **Возможен «параллельный» ран:** база 6.3 могла тренироваться параллельно с 6.2 и получить тот же срез данных (May 18) намеренно. Это единственный сценарий, при котором cutoff ничего не доказывает. Он не опровергнут, но и не поддержан ничем, кроме самой возможности **[infer, низкое доверие]**.

**Итог:** «post-trained GPT-6.2 Astra + новые входные энкодеры». Уверенность в том, что новый претрейн с новыми данными исключён — высокая; в том, что веса базы буквально те же — средняя.

---

## 2. Масштаб: почему цифры, скорее всего, не изменились

### 2.1. Цена: сигнала нет (и это сигнал)

| | GPT-6.2 Astra | GPT-6.3 Astra |
| --- | --- | --- |
| Input / cached / output, $ за 1M | 8.00 / 0.40 / 40.00 | **8.00 / 0.40 / 40.00** |
| Long context (>272K input) | ×2 input, ×1.5 output | **×2 input, ×1.5 output** ($16 / $60) |
| Cache write 30 мин / 12 ч | $10 / $20 | $10 / $20 |
| Fast mode | ×2 (и Ultrafast ×3 до 28.02.2027) | ×2; **Ultrafast не поддерживается** |
| Batch | 50% | 50% |

Источники: [прайс](https://developers.openai.com/api/docs/pricing), [карточка 6.3](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [карточка 6.2](https://developers.openai.com/api/docs/models/gpt-6.2-astra) **[confirmed]**. Ставки совпадают до цента, включая порог 272K и надбавки за длинный контекст.

Вывод: ценовая лестница OpenAI (**Luna $0.50 → Terra $5 → Sol $10 → Astra $40** за 1M output) позиционирует 6.3 Astra ровно на месте 6.2 Astra. Если бы модель была заметно меньше или заметно больше, у OpenAI было бы два стандартных хода — сдвинуть цену (как она сделала в ноябре, срезав Astra 20%) или сдвинуть лимиты вниз. Не сделано ни то, ни другое **[infer]**. Отдельная деталь: у 6.3 **нет Ultrafast** — единственный содержательный регресс в спеке, и он про сервинг (Ultrafast — отдельный, более дорогой пул мощности), а не про модель **[confirmed]**.

### 2.2. «3× лимитов за ту же цену»: политика или дешевизна?

Официально: «We're increasing GPT-6.3 Astra usage by **3x** compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users» ([launch-пост](https://openai.com/index/introducing-gpt-6-3-astra/)) **[confirmed]**. Altman: «we are **3x'ing subscription limits** compared to GPT-6.2, and **it's quite token efficient**» ([@sama](https://x.com/sama/status/2131470545187221862)) **[credible]**.

Разложение на две части:

1. **Политика.** «Usage» в подписках — это учётные единицы, а не токены; OpenAI меняет их административно. Ни один документ не говорит, что 3× — следствие уменьшения модели **[confirmed-отсутствие]**.
2. **Эффективность.** Независимо измеримый сдвиг есть, и он большой: на medium усилии AA фиксирует **13.2k → 7.94k** выходных токенов на задачу (−40%) и **5.8 → 2.3 мин** (−60%) при том же индексе 57 **[confirmed, AA: [6.2](https://artificialanalysis.ai/models/gpt-6-2-astra), [6.3](https://artificialanalysis.ai/models/gpt-6-3-astra)]**. То есть на единицу лимита пользователь получает ~1.6× больше задач, а с тройным лимитом — примерно 4.5–5× работы.

Но на **max** усилии картина обратная: выходных токенов +9% (41k → 44.6k), входных **+116%** (3.1M → 6.7M), стоимость задачи **$4.00 → $6.13 (+53%)** **[confirmed, AA]**. Это ровно то, чего ждёшь от модели, у которой подняли потолок «упорства», а не от модели, которую сделали втрое дешевле в обслуживании. Итог: 3× — комбинация «политика + токен-эффективность», а не доказательство меньшего размера.

### 2.3. Скорость: единственный числовой сигнал — и он загрязнён

Что заявлено: «we're increasing the speeds at which we serve both standard and fast modes by **25%**, making GPT-6.3 Astra our **fastest frontier model to date**» ([launch-пост](https://openai.com/index/introducing-gpt-6-3-astra/)) **[confirmed]**, и это же повторено в пресс-материалах Fortune **[confirmed]**.

Что измерено (AA, endpoint OpenAI, max):

| | 6.2 Astra | 6.3 Astra | Δ |
| --- | --- | --- | --- |
| Intelligence Index | 62 | 64 | +2 |
| Time to first answer token | 216.4 с | **115.2 с** | −47% |
| Output speed (AA, включая TTFT) | 38 tok/s | **57 tok/s** | +50% |
| Время на задачу | 17.9 мин | **13.0 мин** | −27% |
| Выходных токенов на задачу | 41k | 44.6k | +9% |
| Стоимость задачи | $4.00 | $6.13 | +53% |

Пересчёт в «чистую» скорость декодирования (выходные токены ÷ (время задачи − TTFT), моя арифметика по данным AA) **[infer]**:

- max: 41 000/(1074−216) = **47.8** tok/s → 44 600/(780−115) = **67.1** tok/s → **×1.40**
- high: 38.2 → 57.8 tok/s → ×1.51
- medium: 38.4 → 58.8 tok/s → ×1.53

То есть **AA стабильно видит ускорение декодирования в 1.4–1.5×**, а не в заявленные 1.25×. Если бы это был только размер, active params упали бы до ~120B.

Почему я не делаю такой вывод:

1. **OpenAI прямо называет причину** — «new infrastructure… new stack online… optimizations in the inference stack» (Sottiaux, Fortune) **[confirmed]**. Переделка стека на фронтирном кластере легко даёт 1.4× на декодировании (батчинг, спекулятивное декодирование, более дешёвые ядра) без изменения модели.
2. **OpenRouter не подтверждает ускорения:** у OpenAI-endpoint 6.2 → 6.3 это **39 → 40 tok/s** (плоско), у Bedrock — **59 → 43** (падение) ([6.2](https://openrouter.ai/openai/gpt-6.2-astra), [6.3](https://openrouter.ai/openai/gpt-6.3-astra)) **[confirmed]**. Более того, у одной и той же 6.2 Astra разброс по провайдерам 31–63 tok/s (Azure vs Vertex) — метрика OpenRouter меряет инфраструктуру провайдера, а не модель. Для оценки размера она не годится **[infer]**.
3. **Знаменатель AA изменился:** входных токенов на задачу стало вдвое больше (новые agentic-эвалы, больше шагов), поэтому «output speed» AA — гибрид латентности, длины рассуждения и пропускной способности, а не чистый tok/s. Кросс-релизные сравнения AA индикативны, не метрологичны **[infer]**.

**Аккуратная формулировка:** скорость не даёт оснований ни подтвердить, ни исключить изменения активной части; наиболее правдоподобный вариант — та же активная часть (~180B) плюс лучший стек, с вероятностью ~35–40% — её сокращение до ~120–140B. Отсюда центральная оценка **~160B** и широкий диапазон **110–200B**.

### 2.4. Бенчмарки против открытых моделей известного размера

| Модель | Total / Active (заявлено) | AA II v5.0.2 | Цена out, $/1M |
| --- | --- | --- | --- |
| **GPT-6.3 Astra (max)** | n/d (**[infer]** 3.2T / 160B) | **64** | 40 |
| GPT-6.2 Astra (max) | n/d (**[infer]** 3.2T / 180B) | 62 | 40 |
| Claude Fable 5.2 (max) | n/d | 65 | 40 |
| Gemini 4 Neon (xhigh) | n/d (**[infer]** ~2.3T / ~95B) | 62 | 15 |
| Kimi K3.1 Pro | **2.8T / A104B** (заявлено) | 47* | 10 |
| MiniMax M4 | **2.74T / A66B** (заявлено) | 47* | 3.10 |
| Qwen4-Max | **2.4T / A71B** (заявлено) | 43 | 4.50 |
| DeepSeek V4 Pro | **1.65T / A49B** (заявлено) | ~23 | — |

\* значения Kimi/MiniMax по сводке VentureBeat **[credible]**; остальные — страницы AA **[confirmed]**. Открытые модели приведены по нашим прошлым прогонам и прессе, не все перенамерены на v5.0.2 — сравнивать нужно с поправкой.

Что это даёт для масштаба: **бенчмарк не предсказывает размер** (вывод ноября: DeepSeek 1.65T-A49B слабее Flash-Next 125B-A6B). Единственное, что таблица ограничивает — верхнюю границу: модель с 64 пунктами и ценой $40 не может быть маленькой (иначе это был бы беспрецедентный пост-тренинг), и не обязана быть больше 3–4T (Kimi при 2.8T/A104B даёт 47 — разрыв целиком в пост-тренинге и данных).

### 2.5. Косвенный сигнал по total params: фактическая память

AA-Omniscience (проверка фактических знаний) — самая «ёмкостная» метрика из доступных:

| Усилие | 6.2 Astra, accuracy | 6.3 Astra, accuracy |
| --- | --- | --- |
| max | **68.6%** | **65.4%** |
| high | 66.3% | 62.8% |
| medium | 64.2% | 60.4% |
| low | 60.6% | 58.7% |

Плюс рост галлюцинаций: non-hallucination rate 40.9% → 36.0% (max) **[confirmed, AA]**. AA формулирует это как «knows slightly less than its predecessor but is less likely to decline to answer» (пересказ the-decoder) **[credible]**.

Читаю так: **ёмкость хранилища не выросла** — иначе фактический recall при том же пост-тренинге не просел бы во всех режимах. Просадка объясняется сдвигом поведения (меньше отказов, больше уверенных догадок), но она же исключает «мы увеличили total в 1.5–2 раза» **[infer]**. Это второй по силе аргумент после cutoff.

---

## 3. Архитектура: что известно, что выведено

### 3.1. Внутри слоёв — ноль публичных данных

Ни launch-пост, ни системная карточка, ни карточка API, ни прайс не содержат ни одного слова о слоях, экспертах, top-k, attention-схеме или числе параметров **[confirmed-отсутствие]**. Нет и утечек, которые можно было бы привязать именно к 6.3: циркулирующие «внутренние ID» (`gpt-6.2-betelgeuse`, `rc-ada-*`) относятся к 6.2 и о размере не говорят **[rumor]**. Соответственно, все числа в сводной таблице — перенос оценок 6.2; независимого подтверждения у них нет.

### 3.2. Что реально добавилось снаружи: аудио

Официальная формулировка: «GPT‑6.3 Astra can **process sound directly as tokens**, much as it does text and images» и «Until now, our models have relied on tools to analyze recordings, for example by transcribing speech or extracting individual frames from a video» ([launch-пост](https://openai.com/index/introducing-gpt-6-3-astra/)) **[confirmed]**. Это заявление о **нативном** входе: не ASR→текст, а токены звука в том же трансформере.

Технические параметры, из которых можно оценить энкодер (гайд [Audio understanding](https://developers.openai.com/api/docs/guides/audio-understanding)) **[confirmed]**:

- «Each minute of audio takes up about **600 tokens** in the context window» → **10 токенов/с** звука.
- «count **1,200 input tokens per minute**. That figure already includes the **2× audio multiplier**» → биллинг вдвое дороже контекстного представления, но само представление — 600/мин.
- Ограничения: ≤20 минут на запись, ≤100 MiB файл / 50 MiB inline, ≤64 MiB декодированного аудио на запрос; PCM 8–48 кГц → на входе есть ресемплер/фронтенд.

Сравнение: у Gemini аудио — 32 токена/с (≈1920/мин). 10 ток./с — очень агрессивное сжатие, характерное для **нейрального аудиокодека** (дискретные акустические единицы), а не для покадрового спектрограммного патчинга **[infer]**. Практический вывод для масштаба: это отдельный небольшой модуль (порядка 0.3–2B параметров вместе с проекцией), а не второй фронтирный трансформер; «нативность» здесь означает «токены в общей последовательности», а не «отдельная большая аудио-модель» **[infer]**.

Проверяемое следствие: качество аудио-энкодера заявлено на уровне человека в узкой задаче — Fin: «matched human judgments on **204 of 215** clips and got all **30** phone-compressed clips right» ([launch-пост](https://openai.com/index/introducing-gpt-6-3-astra/)) **[confirmed — заявление партнёра]**.

### 3.3. Видео: не отдельный энкодер, а агентный сэмплер + совместное кодирование кадров

Здесь маркетинг («perceive motion and sound directly») расходится с механикой API, и расхождение важное:

- Видео **не является модальностью карточки модели**: в `Modalities` у 6.3 стоят Text / Image / Audio, видео — отдельный инструмент `video_read` в Responses API ([карточка](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [гайд](https://developers.openai.com/api/docs/guides/tools-video-understanding)) **[confirmed]**. AA при этом пишет «supports text, image, speech, and video input» — это их агрегированное описание, не спека **[credible]**.
- Модель **сама решает**, какой интервал и с какой частотой кадров читать: `video_read` возвращает `start_seconds`, `end_seconds`, `frames.fps` (в примере 2 fps), `frames.size` (пример 768×432), `modalities: ["frames","audio"]` и параметр **`compression: 0.05`**, про который сказано: «OpenAI uses it to **reduce the context needed for similar frames**. It doesn't change the requested frame count or set JPEG quality» **[confirmed]**.
- Стоимость: «four 768 × 432 frames use about **1,616 image tokens** before compression» → **≈404 токена на кадр**; «Two seconds of audio add **40 billable input tokens**» → 20/с биллинга = 10 ток./с контекста ×2 **[confirmed]**.

Отсюда: «joint frame encoding» из launch-поста = тот же визуальный энкодер, что и для картинок, плюс слой, склеивающий похожие кадры в меньшее число токенов (параметр `compression`), плюс агентный цикл «посмотреть ещё раз на 4 fps». Никакого отдельного видео-трансформера в контракте не видно; выигрыш на LVBench (89.5% → 90.6% при падении цены ответа с $5.11 до $0.26, [launch-пост](https://openai.com/index/introducing-gpt-6-3-astra/)) **[confirmed]** объясняется именно этим: раньше гоняли покадрово через внешний пайплайн, теперь — сжатые группы кадров и повторные чтения по требованию.

**Оценка размеров внешних частей [infer, низкое доверие]:** аудио-токенизатор + проекция ≈ 0.3–2B; видео/визуальный путь — уже существующий энкодер 6.2 (≈1–3B, оценка по классу) + межкадровый компрессор ≪1B. Итого «вне слоёв» — единицы миллиардов, что на фоне 3T total не влияет ни на цену, ни на скорость.

---

## 4. Спеки: полный набор и техническая природа Persistent mode

| Параметр | Значение | Метка |
| --- | --- | --- |
| Model ID | `gpt-6.3-astra` (Google Cloud; Amazon Bedrock — `openai.gpt-6.3-astra`) | [confirmed] |
| Контекст | 1 050 000; вход ≤922 000; выход ≤128 000 | [confirmed] |
| Reasoning effort | `low`, `medium`, `high`, `xhigh`, `max`; по умолчанию `medium` (AA) | [confirmed] |
| Вход | text, image, audio | [confirmed] |
| Видео | через tool `video_read` (кадры + аудио), server- или client-side | [confirmed] |
| Выход | **только text** (аудиовыхода нет) | [confirmed] |
| Cutoff | May 18, 2026 | [confirmed] |
| Fine-tuning | не поддерживается | [confirmed] |
| Fast mode | да, ×2 цены; **Ultrafast — нет** | [confirmed] |
| Rate limits (Build/Launch/Grow) | 5 000/10 000/15 000 RPM; 1M/4M/40M TPM | [confirmed] |
| AWS-карточка | контекст 1 050 000, **max output 130 000**, EOL «no sooner than» 11.12.2027 | [credible] |

### 4.1. Persistent mode — это не свойство модели

Официально: «Persistent mode gives Astra **more time to work on a single request** than it would typically spend, even at `max` effort… can work for up to **24 hours**» ([гайд](https://developers.openai.com/api/docs/guides/persistent-reasoning)) **[confirmed]**. Технически это:

- параметр запроса `reasoning.experimental.persistent.deadline: "24h"` (**единственное поддерживаемое значение**), при этом `reasoning.effort` **нельзя** задавать одновременно;
- обязательный hosted-инструмент `clock` и, как правило, `background: true`; время в очереди background **считается** в дедлайн;
- дедлайн живёт как объект `reasoning_deadline` в ответе: `activated` на старте, `turn_start` при новом ходе пользователя, `updated` при `configuration_update`; после компакции контекста **не** продлевается;
- по истечении — `status: incomplete`, `reason: reasoning_deadline_exceeded`;
- ограничения: не работает с Conversations API, с `truncation` и с multi-agent в Responses.

Системная карточка описывает то же изнутри: «Persistent mode, in which we give the model a **simulated-time budget**» ([PDF, §2.1](https://deploymentsafety.openai.com/gpt-6-3-astra/gpt-6-3-astra.pdf)) **[confirmed]**. Это бюджет вычислений и времени на стороне сервинга, а не новая способность весов; отсюда и профиль AA: 63 пункта и 83.5k выходных токенов на задачу против 64 и 44.6k у max — «упорнее, но не умнее» **[confirmed, AA]**.

### 4.2. Что persistent mode даёт по бенчмаркам

| Бенчмарк (внутренний OpenAI) | 6.2 Astra max | 6.3 Astra max | 6.3 persistent (≤24 ч) |
| --- | --- | --- | --- |
| Открытые математические задачи | 41.9% (14.7 мин) | 67.3% (44.1 мин) | **78.5%** (13.1 ч) |
| KernelGen 1P (v4) | 39.0% (23.2 мин) | 60.8% (39.6 мин) | **76.5%** (19.4 ч) |

Источник: [launch-пост](https://openai.com/index/introducing-gpt-6-3-astra/) + тайминги в [VentureBeat](https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode) **[confirmed/credible]**. Независимая проверка AA даёт более скромный эффект: на Terminal-Bench-Science 79% против 82.9% у max (то есть **хуже**), на FrontierCode 48.1% против 48.4%, на Terminal-Bench 4.1 63.6% против 66.2% **[confirmed, AA]**. Вывод: режим помогает там, где есть проверяемый критерий успеха и возможность повторять попытки (математика, кернелы), и не помогает (или мешает) там, где критерий размытый **[infer]**.

---

## 5. Замена: что реально произошло с 6.2 Astra

| Канал | Статус | Метка |
| --- | --- | --- |
| ChatGPT (Work/Codex), Plus/Pro | «GPT-6.3 Astra **can replace a saved GPT-6.2 Astra selection** in Work»; в пикере предлагается 6.3 | [confirmed, ChatGPT release notes 11.12] |
| API | `gpt-6.2-astra` **жива**, в таблице [deprecations](https://developers.openai.com/api/docs/deprecations) её нет → **даты отключения не объявлено** | [confirmed-отсутствие] |
| Позиционирование | 6.2 Astra убрана из «Flagship models» на [странице моделей](https://developers.openai.com/api/docs/models) (там 6.3 Astra, 6.2 Sol, 6.1 Terra, 6 Luna) и из Standard/Fast прайса; осталась в Ultrafast (промо до 28.02.2027) и Batch | [confirmed] |
| Сторонние трекеры | AA: «This model is deprecated… we benchmark it every 18 hours instead of every 6» | [confirmed, AA] |
| AWS | 6.3 Astra «EOL no sooner than 11.12.2027», lifecycle Active; карточка 6.2 Astra остаётся | [credible] |

Практический вывод: **фактическая замена без формальной депрекации** — паттерн OpenAI 2026 года (так же было с 6 → 6.2). Для тех, кто строит на API, риск не в дате shutdown, а в том, что модель тихо перестаёт обновляться (AA уже снизила частоту замеров). Планировать миграцию стоит по «6 месяцев +», а не по объявленной дате **[infer]**.

### 5.1. Будет ли GPT-6.3 Sol

Официально — **нет**: в launch-посте, release notes, прайсе и списке моделей нет `gpt-6.3-sol`; OpenAI прямо оставляет 6.2 Sol как «go-to model for everyday work» **[confirmed-отсутствие]**. Вторичные источники: «OpenAI did not announce a GPT-6.3 Sol in this post; the 6.2 Sol line remains the lower-cost…» ([explainx](https://explainx.ai/blog/openai-gpt-6-3-astra-launch-pricing-benchmarks-december-2026)) **[credible]**; prediction-рынки и «утечки» называют окно начала января 2027 (Manifold, eroteme, llm-countdowns: «GPT-6.3 Sol Jan 5, 2027») **[rumor]**. Учитывая, что 6.2 → 6.3 Astra заняло 24 дня, появление 6.3 Sol в течение месяца-двух правдоподобно, но это экстраполяция цикла, а не анонс **[infer]**.

---

## 6. Противоречия между источниками и популярные слухи

| # | Противоречие | Оценка |
| --- | --- | --- |
| 1 | **Скорость:** OpenAI — «+25% в standard и fast»; AA — ускорение декодирования ×1.4–1.5; OpenRouter — плоско у OpenAI (39→40 tok/s) и падение у Bedrock (59→43) | Все три могут быть верны одновременно: 25% — это про конкретный режим на своём стеке; AA меряет end-to-end с изменившимся профилем токенов; OpenRouter меряет инфраструктуру провайдера (у одной и той же 6.2 разброс 31–63 tok/s). Для оценки размера не годится ни один из трёх **[infer]** |
| 2 | **Стоимость:** OpenAI — «lowest cost per task at medium effort» ($1.01); AA — $6.13 против $4.00 у 6.2 на **max** | Оба факта верны, потому что про разные усилия. На medium 6.3 действительно дешевле конкурентов; на max 6.3 дороже своей предшественницы из-за удвоения входных токенов (+116%). Смешивать нельзя — это самая частая ошибка в пересказах релиза **[infer]** |
| 3 | **Cutoff:** документы OpenAI — 18.05.2026; тестеры «маршрутизировались на модель с меткой 6.3» и оценили cutoff как июнь 2026 ([atomicagent/CellCog](https://atomicagent.io/blog/gpt-6-3-astra-vs-gpt-6-2-astra/)) | Документы авторитетнее: probing-тесты на «знание событий» дают ошибку ±недели и путают свежие веб-данные с весами. **[rumor]** против **[confirmed]** |
| 4 | **Max output:** OpenAI 128 000 против AWS 130 000 | Разные округления/квоты провайдера. Для планирования брать 128K **[infer]** |
| 5 | **Статус 6.2 Astra:** «заменена» (ChatGPT-пикер, отсутствие в флагманах, метка deprecated у AA) vs «не deprecated» (нет строки в deprecations) | Не противоречие, а два разных смысла: продуктовая замена без API-депрекации. Формально модель жива и без даты отключения **[confirmed]** |
| 6 | **«Нативные» модальности:** маркетинг — «perceive motion and sound directly»; API — видео через tool `video_read`, кадры как image-токены | Маркетинг прав в главном (токены звука идут в тот же трансформер, без ASR), но «нативность» видео ограничена: сэмплирование кадров делает инструмент, а не отдельный видео-энкодер. VentureBeat называет это «single biggest architectural addition» — это оценка журналиста, не OpenAI **[credible]** |
| 7 | **«Умнее» vs «знает меньше»:** AA II +2 (62→64), но Omniscience accuracy −3 пункта и галлюцинации +5 | Не противоречие: reasoning/agentic вырос, фактическая память просела из-за сдвига поведения (меньше отказов). Для оценки total params важно второе **[infer]** |
| 8 | **«103 tok/s»** у 6.3 Astra против 102 у 6.2 ([orcarouter](https://www.orcarouter.ai/blog/openai-astra-gpt-6-leak)) | Роутерная метрика собственного пула; сама статья датирована 24.11 при описании релиза 11.12 — признак AI-контента. Не использовать **[rumor]** |

**Слухи, которые стоит явно отклонить или пометить:**

- «У 6.3 cutoff июнь 2026» — отклонён (см. #3) **[rumor]**.
- «OpenAI уже имеет внутри модель сильнее 6.3 Astra» (@deredleritt3r) — правдоподобно по определению (лабы всегда имеют next), но к масштабу 6.3 отношения не имеет **[rumor]**.
- «GPT-6.3 Sol выйдет 5 января 2027» — prediction-рынки и countdown-сайты, не анонс **[rumor]**.
- «Bel / 10T+ параметров» — это про **следующее** поколение (wccftech, август 2026), не про 6.3 **[rumor]**.
- «Astra использует recurrent depth / looped transformers» — статья The Information (сентябрь 2026) про **GPT-6**, к 6.3 не привязана; в документах 6.3 ничего подобного нет **[rumor]**.
- «1.1–1.8T compute-equivalent active params» — community back-of-envelope по GPT-6, методика «compute-equivalent» несопоставима с реальными active params **[rumor]**.

---

## 7. Метод и ограничения

- Ресерч выполнен **13.12.2026**, через 2 дня после релиза. Независимые замеры есть только у AA и OpenRouter; окно AA — 5 дней, у 6.3 в OpenRouter всего 3 эндпоинта (нет Azure и Vertex, которые есть у 6.2), поэтому кросс-провайдерные сравнения неполные.
- **AA-индекс v5.0.2 менялся между релизами** (состав и веса эвалов), поэтому «+2 пункта» и особенно «стоимость задачи» — индикативны, а не метрологичны. Дельта выходных токенов на задачу (13.2k → 7.94k на medium) устойчивее, чем дельта индекса.
- Системная карточка (111 страниц) прочитана целиком в текстовом слое: **никаких** данных о параметрах, compute, архитектуре, стадиях обучения и lineage там нет; раздел «Model Data and Training» — шаблон из двух абзацев.
- Epoch AI уже завёл запись `GPT-6.3 Astra` в [all_ai_models.csv](https://epoch.ai/data/all_ai_models.csv), но поля `Parameters` и `Training compute` у неё **пустые** (проверено скачиванием файла). Единственный сторонний якорь по compute — GPT-6: 9.4e26 FLOP, ≥100 000 GB200s.
- Reddit/HN напрямую не читались (капча/блокировки) — цитаты сообщества взяты из агрегаторов Techmeme и помечены соответственно.
- Часть вторичных сайтов (orcarouter, atomicagent, casrai, layer3labs, explainx) — AI-генерируемый контент с признаками обратной датировки; использованы только как указатели на факты, которые затем проверялись по первоисточникам. Всё, что не подтвердилось, помечено **[rumor]**.

### Что изменило бы оценку (falsifiers)

1. Любая официальная формулировка «new base model» / «continued pretraining» / «trained from scratch» в обновлении системной карточки или в интервью — сдвинет вердикт к «новый претрейн» (сейчас таких слов нет).
2. Смена cutoff в следующем снапшоте документации — покажет, что ран всё-таки получил новый срез данных.
3. Правдоподобная утечка числа параметров/слоёв (уровня SemiAnalysis или The Information с конкретикой) — заменит раздел 3 целиком.
4. Публикация цен ниже $8/$40 при следующем обновлении модели — сильный сигнал меньшей активной части; сохранение цены при росте качества, наоборот, поддерживает «тот же размер + лучший пост-тренинг».
5. Появление `gpt-6.3-sol` с иным cutoff — покажет, что 6.3 — это семейство с отдельными ранами, и позволит разделить «размер линейки» и «размер модели».

---

## 8. Короткий ответ на вопрос брифа

**GPT-6.3 Astra — это не новый претрейн, а пост-тренинг GPT-6.2 Astra с добавленными нативными аудио- и видеовходами.** Доказательства: неизменный knowledge cutoff (18.05.2026 у обеих), 24 дня между релизами при фронтирном масштабе обучения в сотни тысяч ускорителей, полное отсутствие в документах любых формулировок о базе, шаблонный раздел «Model Data and Training», и прямые слова сотрудников о «коротком сроке» и «next one» впереди. Против — только то, что новые модальности физически требуют отдельной стадии обучения, поэтому точнее говорить «пост-тренинг + расширение модальностей», а не «чистый SFT/RL».

**Масштаб — тот же класс: ~3.2T total (2.5–4.0T) и ~160B active (110–200B), уверенность низкая.** Цена, контекст, cutoff и профиль factual recall не изменились; единственный числовой сигнал (декодирование быстрее в 1.4–1.5×) объясняется официально заявленной переделкой inference-стека, а не уменьшением модели. Для сравнения с открытыми: Astra — «самая большая активная часть» среди известных (Kimi K3.1 Pro 2.8T-A104B, MiniMax M4 2.74T-A66B, Qwen4-Max 2.4T-A71B), но разрыв в 17 пунктов AA-индекса с Kimi обеспечивается пост-тренингом и данными, а не параметрами.

**Что важно для практики:** 6.3 Astra заменяет 6.2 Astra в ChatGPT, но в API формально не депрецирована (даты отключения нет); «Persistent mode» — это режим API с дедлайном 24 ч и инструментом `clock`, а не свойство весов; видео — это `video_read` с кадрами как image-токенами, а не отдельная видео-модель; аудиовыхода у модели нет.
