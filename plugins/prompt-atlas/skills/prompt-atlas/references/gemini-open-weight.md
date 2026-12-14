# Gemini and open-weight models

Last verified: 2026-12-02. Names and parameters came through summarised page fetches; confirm exact wording on the
live pages. Open-weight advice is per model card, so it applies to that card's model, not the whole family.

## Google Gemini
Sources: https://aistudio.google.com/docs/prompting-strategies · /thinking · /long-context · /structured-output ·
/whats-new-gemini-3.6 · https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md
(ai.google.dev docs redirect to aistudio.google.com/docs).

- Put essential constraints, persona and output format in the system instruction or at the very start of the prompt.
- **Long context:** all context first, the question or instruction at the very end, with a transition phrase.
  Multi-needle retrieval is less accurate than single-needle.
- **Gemini 3 style:** direct and precise wording, no persuasive language, one delimiter style (XML or Markdown),
  define ambiguous terms. Default output is concise; ask for conversational or detailed answers explicitly.
- **Few-shot:** include a few varied examples; too many overfit. Keep the format identical across examples.
- **Sampling:** the newest generations (documented as 3.6+ and 4) ignore `temperature`, `top_p`, `top_k`, and the
  docs say future models may return HTTP 400 for them. Earlier Gemini 3 models should keep defaults. For
  determinism write explicit rules in the system instruction.
- **Thinking:** `thinking_level` (minimal to xhigh, support varies by model) replaces `thinking_budget` on newer models.
  Minimal suits extraction, routing and classification; use medium or high for tool-using and multi-step work.
  Step-by-step output is usually unnecessary because the models reason internally.
  In stateless use, resend thought blocks and signatures unchanged.
- **Format control:** use `system_instruction`, not prefilled model turns.
- **Structured output:** use `description` fields and specific types; only some constraints (`minItems`, `maxItems`)
  are enforced, others are silently stripped, so validate in code. Deep schemas can return 400.
- **Caching:** cached content before the variable query, order fixed; implicit caching needs a large shared prefix.
- **Multimodal:** treat modalities as equal inputs and reference each one explicitly in the instruction.
- **Gemini CLI:** `GEMINI.md` globally (in the user's Gemini folder), per workspace, and loaded near accessed files;
  supports `@file.md` imports; `/memory show` and `/memory reload`.

## DeepSeek
Sources: https://huggingface.co/deepseek-ai/DeepSeek-R1 · https://api-docs.deepseek.com/guides/thinking_mode
- R1 model card: temperature 0.5 to 0.7 (0.6 suggested); no system prompt, put everything in the user prompt;
  for math ask for step-by-step with the final answer in `\boxed{}`; force the reply to start with `<think>\n`
  if the model skips thinking.
- API thinking mode: `temperature` and penalty parameters have no effect; with tools, previous `reasoning_content`
  must be passed back or the API returns 400.

## Qwen
Sources: https://huggingface.co/Qwen/Qwen3-235B-A22B · https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Qwen3 thinking mode: T=0.6, TopP=0.95, TopK=20, MinP=0; non-thinking T=0.7, TopP=0.8. The card says not to use
  greedy decoding in thinking mode. `enable_thinking` is a chat-template argument; `/think` and `/no_think` only work
  when it is on. Keep only the final answer, not the thinking, in multi-turn history.
- The 2507 instruct variants are non-thinking only; `enable_thinking=False` is no longer needed.

## Llama
Source: https://dev.meta.ai/llama/docs/model-cards-and-prompt-formats/llama3_3
- Use the exact chat template tokens (`<|start_header_id|>`, `<|eot_id|>`, ...); the system header holds instructions
  and function definitions. No sampling recommendation on that page. Llama 4 was not verified.

## Mistral
Sources: https://docs.mistral.ai/capabilities/completion/prompting_capabilities/ ·
https://huggingface.co/mistralai/Magistral-Small-2509
- Define role and task, use Markdown or XML sections, few-shot as user/assistant turns, avoid vague or contradictory
  terms, do not ask for exact word counts, prefer worded rating scales. If you cannot control the system prompt,
  prepend it to the user message.
- Magistral: T=0.7, top_p=0.95, reasoning in `[THINK]...[/THINK]` encoded as special tokens (use `mistral-common`);
  quality may degrade past roughly 40k context.

## General for small or quantised local models
No official source verified. Practical hypothesis to test, not a fact: smaller models follow shorter, more literal
prompts better and benefit from explicit formats and examples; always evaluate on your own cases.

## Not verified
Gemini 2.5 `thinking_budget` details, media ordering rules, Llama 4 format, current Mistral Large/Small notes,
official statements on quantisation, DeepSeek's newest model-card sampling advice.
