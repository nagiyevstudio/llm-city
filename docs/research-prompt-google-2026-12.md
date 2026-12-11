# Промпт для глубокого исследования: квартал Google, декабрь 2026

Для Gemini Deep Research или другого агента-исследователя. Ответ — на русском, с таблицей и ссылками.
Результат положить в `docs/research-google-2026-12.md`. Разделы независимы, можно гнать по одному.

---

Research task: bring our estimates for Google's closed models up to date after the releases of November–December 2026. For each model, estimate scale and architecture, and decide whether it is a new pretrain or adapted / post-trained from an earlier model. Also tell which older models each one replaces. Answer in Russian.

Google does not publish parameter counts. Expect most numbers to be inferences, and be explicit about that. I need a sensible scale estimate to compare with open models of known size, not false precision.

## Open models of known size, for comparison

Kimi K3.1 Pro 2.8T-A104B, MiniMax M4 2.74T-A66B (MoE, official), Qwen4-Max 2.4T-A71B (official), DeepSeek V4 Pro 1.65T-A49B, Inkling 975B-A41B, Mistral Large 4 ~1T-A52B, Qwen4-35B-A3B, gpt-oss-120b 117B-A5.1B.

## Our current Google estimates (all low confidence)

| Model                 | Released   | Total  | Active | Layers | Experts (top-k) | Built from                 |
| --------------------- | ---------- | ------ | ------ | ------ | --------------- | -------------------------- |
| Gemini 4 Argon        | 2026-10-13 | ~2.3T  | ~122B  | 120    | 384 (16)        | new pretrain               |
| Gemini 4 Carbon       | 2026-10-28 | ~2.3T  | ~122B  | 120    | 384 (16)        | Argon, post-trained (card) |
| Gemini 4 Hydrogen     | 2026-11-12 | ~600B  | ~60B   | 96     | 192 (16)        | "adapted from Carbon"      |
| Gemini 3.5 Flash-Lite | 2026-07-21 | ~67B   | ~8B    |        |                 | Gemini 3.1 Flash-Lite      |
| Gemini 3.5 Transcribe | 2026-08-26 | ~1.6T  | ~63B   |        |                 | Gemini 3 Pro (speech)      |
| Nano Banana 2.1       | 2026-10-06 | ~374B  | ~21B   |        |                 | Gemini 3.6 Flash (image)   |

Earlier research: `docs/research-google-gemini.md`, `docs/research-google-gemini-2.md`, `docs/research-2026-11.md` (section on Hydrogen).

## 1. Gemini 4 Neon

Reportedly released November 18, 2026, model id `gemini-4-neon`, 1M context. Model card: https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf (index: https://deepmind.google/models/model-cards/). Press says the card calls it "adapted from Carbon" and points to Carbon for architecture.

Questions:
- Exact wording of the card about its origin. Is Neon a larger, smaller or same-size sibling of Carbon? Where does it sit in the lineup next to Carbon and Hydrogen (price, speed, tier)?
- Total and active parameters, layers, experts, if it is a separately sized model.
- Context, max output, input and output modalities, knowledge cutoff, API price.

## 2. Is Gemini 4 Argon superseded?

- Is Argon still offered in the API / Gemini app, deprecated, or replaced by Carbon or Neon? Quote deprecation notices or model-list changes.
- Does Carbon remain the current flagship, or did Neon take its place?

## 3. Gemini 4 Live and Gemini 4 Live Translate

Reportedly introduced December 2, 2026 (https://uni-sine.com/articles/ai/google-releases-gemini-4-live-and-live-translate). Live: spoken conversation in the Gemini app and Search Live. Live Translate: real-time speech-to-speech translation in 70+ languages, in Google Translate. Preview in AI Studio and the Gemini Live API.

Questions:
- Official model cards and exact model ids. What base model each is built on (Hydrogen? Carbon? a dedicated audio model?).
- Are these native audio-in / audio-out models, or a pipeline (speech recognition, text model, speech synthesis)?
- Scale estimates: total and active parameters, from speed, latency, price and any official hints.
- Input and output modalities, latency, context window, price.
- Do they replace Gemini 3.5 Transcribe or any earlier Live / native-audio model? Is Gemini 3.5 Transcribe still current?

## 4. Nano Banana 3

Reportedly released December 8, 2026, model id `gemini-nano-banana-3`: layers and object editing, transparent backgrounds, SVG output; from $0.034 per image (https://www.testingcatalog.com/google-launches-nano-banana-3-with-layers-and-object-editing/). Some reports say Google's docs do not list it yet.

Questions:
- Official announcement and model card. What base model it is built on (Nano Banana 2.1 was built on Gemini 3.6 Flash; is NB3 on Hydrogen or another Gemini 4 model?).
- Is it an autoregressive Gemini model with image output, a diffusion decoder, or a hybrid? Any separate image decoder and its size?
- Scale estimate. Price per image vs Nano Banana 2.1.
- Does it fully replace Nano Banana 2.1?

## Evidence to look for, roughly in this order of value

- Official material: model cards, launch posts, API docs, model lists, pricing and deprecation pages, staff statements. Quote exactly what is said about scale, origin or architecture.
- Serving speed and latency vs the predecessor (Artificial Analysis, OpenRouter, Vertex AI).
- Benchmark scaling vs open models of known size.
- Credible reporting (The Information, SemiAnalysis). Treat rumours explicitly as rumours.

## Output

- One table: model, total params (central and range), dense or MoE, active params, layers, experts and top-k, parts outside the layers (audio encoder and decoder, image decoder etc.), context window, input and output modalities, realtime or not, confidence (high, medium, low), key evidence.
- For each model a verdict "new pretrain / adapted from X / post-trained X / distilled smaller model", with evidence and confidence.
- A list "replaces → replaced model", with evidence: which of Argon, Gemini 3.5 Transcribe, Nano Banana 2.1 (and any other model in the table above) are superseded.
- For each number, 1–3 sentences of reasoning with source links, marked "confirmed", "credible report" or "my inference".
- Contradictions between sources and popular rumours with your assessment.

A well-argued range is far more useful than a confident single number. If evidence is too thin for some parameter, say so.
