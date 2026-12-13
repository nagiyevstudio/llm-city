# Промпт для глубокого исследования: GPT-6.3 Astra

Для Gemini Deep Research, ChatGPT, Accio или другого агента-исследователя. Ответ — на русском, с таблицей и ссылками.
Результат положить в `docs/research-gpt-6-3-astra-<исследователь>.md`.

---

Research task: estimate the scale and architecture of OpenAI GPT-6.3 Astra, released December 11, 2026, and decide whether it is a new pretrain or a post-trained / upgraded version of GPT-6.2 Astra. Answer in Russian.

OpenAI does not publish parameter counts. Expect most numbers to be inferences, and be explicit about that. I need a sensible scale estimate to compare with open models of known size, not false precision.

## What is reported so far (verify against OpenAI's own pages)

- Released December 11, 2026 in ChatGPT, Codex and the API as `gpt-6.3-astra`, about three weeks after GPT-6.2 Astra (November 17, 2026), which it replaces. Press: CNBC, Fortune, VentureBeat, MacRumors, DataCamp.
- API price unchanged from GPT-6.2 Astra: $8 input, $0.40 cached input, $40 output per million tokens. Subscribers get three times the Astra usage of 6.2.
- New: "perceive motion and sound directly" (native audio and video input?), a 24-hour "Persistent mode".
- Sam Altman says it addresses the negative feedback on GPT-6.2 Astra.

## Our current OpenAI estimates (all low confidence)

| Model         | Released   | Total  | Active | Layers                     | Experts (top-k) | Input       |
| ------------- | ---------- | ------ | ------ | -------------------------- | --------------- | ----------- |
| GPT-6.2 Astra | 2026-11-17 | ~3.2T  | ~180B  | 1 dense + 111 MoE          | 192 (10)        | text, image |
| GPT-6.2 Sol   | 2026-11-17 | ~1.2T  | ~71B   | 1 dense + 87 MoE           | 160 (8)         | text, image |
| GPT-6.1 Terra | 2026-10-26 | ~480B  | ~28B   | 1 dense + 63 MoE           | 128 (6)         | text, image |
| GPT-6 Luna    | 2026-09-23 | ~145B  | ~8B    | 40 MoE                     | 128 (4)         | text, image |

Earlier research: `docs/research-openai-gpt6.md`, `docs/research-2026-11.md` (section on GPT-6.2).

## Open models of known size, for comparison

Kimi K3.1 Pro 2.8T-A104B, MiniMax M4 2.74T-A66B, Qwen4-Max 2.4T-A71B, DeepSeek V4 Pro 1.65T-A49B, Inkling 975B-A41B, Mistral Large 4 ~1T-A52B, gpt-oss-120b 117B-A5.1B.

## Questions

1. **Origin.** New pretrain, or GPT-6.2 Astra with more post-training and new input modalities? Check the system card, knowledge cutoff of 6.2 vs 6.3, wording about training, and whether three weeks is enough for anything but post-training. Is there an official phrase like "built on", "based on", "new base model"?
2. **Scale.** Total and active parameters. What do the unchanged price, the 3× higher subscription limits and measured output speed (Artificial Analysis, OpenRouter) say compared with 6.2 Astra? A 3× usage increase at the same price may mean a cheaper-to-serve model, or just a policy change: weigh both.
3. **Architecture.** Layers, experts, top-k, if anything is known or credibly reported. Is "perceive motion and sound directly" a native audio and video encoder inside the model, or an external pipeline? Any size hints for these encoders.
4. **Specs.** Context window, max output, exact input and output modalities (does it output audio?), knowledge cutoff, what "Persistent mode" is technically (long-running agent session, not a model property?).
5. **Replacement.** Does it fully replace GPT-6.2 Astra in the API (deprecation date)? Is a GPT-6.3 Sol or other 6.3 model announced or expected?

## Evidence to look for, roughly in this order of value

- Official material: launch post, system card, API model page, pricing and deprecation pages, staff statements. Quote exactly what is said about scale, compute, training or architecture.
- Serving speed and time to first token vs GPT-6.2 Astra (Artificial Analysis, OpenRouter).
- Benchmark scaling vs open models of known size.
- Credible reporting (The Information, SemiAnalysis). Treat rumours explicitly as rumours.

## Output

- One table: total params (central and range), dense or MoE, active params, layers, experts and top-k, parts outside the layers (vision, audio, video encoders), context window, input and output modalities, confidence, key evidence.
- A clear verdict "new pretrain / post-trained GPT-6.2 Astra / other", with evidence and confidence.
- For each number, 1–3 sentences of reasoning with source links, marked "confirmed", "credible report" or "my inference".
- Contradictions between sources and popular rumours with your assessment.

A well-argued range is far more useful than a confident single number. If evidence is too thin for some parameter, say so.
