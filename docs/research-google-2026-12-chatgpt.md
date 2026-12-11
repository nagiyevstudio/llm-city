# Google Gemini: обновление оценок на 11 декабря 2026

## Итог исследования

Исследование выполнено по приложенному ТЗ `research-prompt-google-2026-12.md`, причём исходные даты, названия, lineage и численные оценки из него не принимались как установленные факты. Все четыре ключевых декабрьско-ноябрьских объекта — Gemini 4 Neon, Gemini 4 Live / Live Translate и Nano Banana 3 — подтверждены официальными материалами Google/DeepMind.

Главная коррекция касается архитектурной точности. Google подтверждает для Argon только **large-scale sparse MoE Transformer**, но не публикует число слоёв, экспертов, top-k, total или active parameters. Поэтому прежние значения вроде `2.3T / 122B / 120 layers / 384 experts top-16` не имеют достаточного независимого подтверждения и не должны храниться как quasi-factual specs. Argon при этом действительно является новым pretrain: Google прямо пишет, что это новый frontier model, не являющийся модификацией или fine-tune предыдущей модели.

Для рабочего сравнения с открытыми MoE я оставил только широкую оценку Argon/Carbon порядка **~2T total, диапазон 1.2–3T; ~80B active, диапазон 50–140B**, с низкой уверенностью. Такой класс совместим с реально раскрытыми Kimi K3.1 Pro 2.8T/104B, Qwen4-Max 2.4T/71B, DeepSeek V4 Pro 1.6T/49B, Inkling 975B/41B и Mistral Large 4 ~1T/49–52B, но не позволяет восстановить точную архитектуру Google.

## Neon, Carbon, Argon и Hydrogen

Для **Gemini 4 Neon** точная формулировка model card: *“Gemini 4 Neon is adapted from Gemini 4 Carbon.”* Карта отсылает за архитектурой к Carbon, но не говорит, что Neon меньше, больше или имеет идентичный parameter count. Neon имеет 1M unified context, до 64K обычного synchronous output и до 1M через background long decode; knowledge cutoff — март 2026. Цена составляет $3/M input, $15/M output и $0.15/M cached input.

Продуктовая иерархия также прояснилась: Carbon предназначен для hardest long-horizon work, Hydrogen — для fast everyday execution, а Neon занимает промежуточный production-oriented tier. Google по-прежнему называет Carbon своей strongest/most capable reasoning моделью; Neon его как флагман не заменил. Поэтому моя рабочая оценка Neon — **~1.8T total [1–3T], ~70B active [40–120B]**, но confidence low: более высокая скорость и меньшая цена могут происходить от routing, serving, quantization/speculative decoding или post-training, а не меньшего total parameter count. Artificial Analysis действительно показывает Neon примерно около 100 tok/s, Hydrogen около 170–185 tok/s, тогда как Carbon в последних измерениях заметно медленнее; сама AA при этом не указывает parameter count ни для одной из этих закрытых моделей.

**Argon уже superseded на уровне продукта.** На 11 декабря endpoint ещё функционирует, но официальная pricing page помечает его deprecated: с **15 декабря 2026** он перестаёт выбираться в AI Studio, а вызовы `gemini-4-argon` автоматически маршрутизируются в `gemini-4-carbon` по тарифам Carbon. Neon указан отдельно как более быстрый и дешёвый вариант. Таким образом, строгая связь замены — **Argon → Carbon**, а не Argon → Neon.

Carbon официально **“is based on Gemini 4 Argon”**, причём его card ссылается на Argon architecture. Это гораздо лучше согласуется с post-training/derived checkpoint, чем с независимым новым pretrain. Hydrogen аналогично официально описывается как adaptation of Carbon; его существенно меньшая цена и более высокая throughput позволяют предполагать меньший active compute, но не доказывают distillation. Поэтому для Hydrogen я снизил рабочую оценку примерно до **~0.8T total [0.4–2T], ~40B active [20–70B]**, сохранив низкую уверенность.

## Live, Live Translate и Transcribe

Самое существенное опровержение исходной гипотезы: **Gemini 4 Live и Gemini 4 Live Translate не являются подтверждёнными Hydrogen-base моделями**. Official Gemini 4 Audio card говорит, что они **“are primarily based on Gemini 3 Pro, with extended capabilities from Gemini 4 Hydrogen.”** Live принимает audio, images, video и text; Live Translate — audio; обе модели выводят audio и text. Контекст — до 128K, output — до 64K.

Точные API IDs подтверждены: `gemini-4-live` и `gemini-4-live-translate`. Для Live цена составляет $0.75/M text input, $3/M audio input, $1/M image/video input, $4.50/M text output и $12/M audio output. Live Translate стоит $3.50/M audio input и $21/M audio output, что Google оценивает примерно в $0.0368 за минуту combined audio.

Google описывает эти endpoints как realtime/native audio models, а не как внешний ASR → text LLM → TTS cascade. Для Live заявлена initial latency **0.39 секунды**, более чем втрое быстрее Gemini 3.8 Live; Live Translate сокращает старт перевода с более чем трёх до менее двух секунд и поддерживает более 70 языков. Эти цифры недостаточны для восстановления размера backbone, поэтому для Live/Translate я сознательно **не дал parameter estimate**: стоимость и latency здесь слишком сильно зависят от audio codec, streaming, speech decoder и serving stack.

Gemini 4 Live является поколенческим successor для **Gemini 3.8 Live**, а Live Translate — для **Gemini 3.5 Live Translate**; официальный launch прямо говорит, что новые модели build on эти две предыдущие ветки. Но они **не заменяют Gemini 3.5 Transcribe**. Прямые successors появились только **10 декабря**: `gemini-transcribe-1` и `gemini-transcribe-live-1`. Их model card называет audio-to-text моделями, **adapted from Gemini 3 Pro**. Google прямо сравнивает их с predecessors Gemini 3.5 Transcribe / Live и показывает улучшение WER и throughput. При этом 3.5 Transcribe на 11 декабря всё ещё документирован и не имеет объявленной retirement date, поэтому корректно говорить **superseded by newer generation, but not retired**.

## Nano Banana 3

**Nano Banana 3 официально существует**, опубликован 8 декабря и имеет ID `gemini-nano-banana-3`. Основная lineage отличается от исходной гипотезы: card говорит **“Nano Banana 3 is adapted from Gemini 3.6 Flash.”** Hydrogen указан лишь как пример другой Gemini-модели, которая включает отдельные extended capabilities. Поэтому трактовать NB3 как Hydrogen-derived image model неправильно.

Google подтверждает native RGBA transparency, layer decomposition, object segmentation/editing, layered SVG, до 8K output и model-specific image workflows. Operational API limits составляют **131,072 input tokens и 65,536 output tokens**. При этом model card использует более широкую формулировку о контексте до 1M, поэтому для реального endpoint я считаю 131K надёжным serving limit, а 1M — capability-envelope, который нельзя автоматически переносить на API.

Цена NB3 на общих разрешениях **не выросла относительно NB2.1**: $0.0336 за 1K, $0.0504 за 2K и $0.113 за 4K; новый 8K tier стоит $0.3402. Google Cloud отдельно говорит, что 1K NB3 стоит столько же, сколько Nano Banana 2.1.

Доказательств отдельного diffusion decoder, его размера или конкретной AR+diffusion hybrid architecture я не нашёл. Официальные материалы говорят о native image generation в Gemini lineage, но этого недостаточно, чтобы утверждать либо «чистый autoregressive image output», либо наличие самостоятельного diffusion backend. Поэтому прежнюю оценку NB2.1 ~374B/~21B и любую аналогичную цифру для NB3 я бы пока исключил из основной таблицы.

NB3 является новым **primary Gemini image model**, и документация содержит прямой migration path с Nano Banana 2.1. Но это пока не полный retirement: lifecycle page на 11 декабря показывает и `gemini-nano-banana-3`, и `gemini-nano-banana-2.1` как активные модели без объявленной даты отключения.

## Обновлённые verdicts

Итоговая lineage выглядит так: **Argon — новый Gemini 4 pretrain; Carbon — post-trained/derived Argon; Neon — adaptation of Carbon; Hydrogen — adaptation of Carbon; Gemini 4 Live/Live Translate — прежде всего Gemini 3 Pro с extended Hydrogen capabilities; Transcribe 1/Live 1 — Gemini 3 Pro audio-to-text adaptations; Nano Banana 3 — adaptation of Gemini 3.6 Flash с отдельными Hydrogen-enabled capabilities.** Эти связи непосредственно подтверждаются model cards.

Главный пересмотр прежних оценок — отказ от ложной точности. Для Argon/Carbon/Neon/Hydrogen имеет смысл сохранять только широкие рабочие parameter ranges; для Live, Live Translate, Transcribe и Nano Banana 3 доказательств недостаточно даже для полезного central estimate. Числа layers/experts/top-k `120 / 384 / 16` и `96 / 192 / 16` в доступных официальных и достаточно надёжных независимых источниках подтверждения не получили.
