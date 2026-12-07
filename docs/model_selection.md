# Model-selection sheet (Lab 1a)

Team: ____________  Date: ____________

Send the four messages in `data/lab1a_messages.txt` to each model. Fill one row per model.

| Model ID and provider | Understood intent (0–4) | Right language style (0–4) | Response time (s, rough) | Tokens in / out for the Franco-Arabic message | Licence (from the model card) | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| gemini-3.5-flash-lite — Google | 4 | 3 | 1.93 | 43/222 | Proprietary — Google API terms | Recommended – Fast responses and good multilingual intent understanding. Suitable for high-volume customer support.|
| openai/gpt-oss-20b — Groq | 3 | 2 | 2.2 | 280/341 | Apache 2.0 | Alternative – Good intent understanding and detailed reasoning, but slower in this test. Suitable for more complex customer queries.|

**What surprised you?** (two sentences)
Gemini 3.5 Flash-Lite handled all four messages with a relatively fast average response time of 1.93 seconds, while GPT-OSS-20B showed more detailed reasoning but appeared slower in my test. Both models understood the customers' intentions, but neither consistently preserved the exact language style, especially Franco-Arabic.

**Which model would you use for Dukkan, and for which job?** (one sentence)
I would use Gemini 3.5 Flash-Lite as Dukkan's primary model for fast, high-volume customer support, while keeping GPT-OSS-20B as a potential alternative for more complex reasoning tasks after further performance testing.