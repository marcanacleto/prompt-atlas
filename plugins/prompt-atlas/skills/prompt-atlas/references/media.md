# Image, video and audio models

Last verified: 2026-12-02. Versions in this space change in weeks. Every model name here is "as of 2026-12";
parameters and syntax belong to the vendor's live docs, not to this file. Transferable advice is marked.

## Transferable (image)
- Describe in plain language: subject, setting, style/medium, lighting, composition; photoreal prompts also
  benefit from shot type, camera angle and lens. More specific description gives more control.
- Text in images: quote the exact text, describe the font style plainly, describe the overall design.
- Editing: say explicitly what must stay unchanged; refer to multiple inputs by position ("image 1").
- Negative prompts are not universal. FLUX: not supported, describe the positive opposite instead
  (https://docs.bfl.ai/guides/prompting_summary). Midjourney: naming what you do not want can backfire,
  and its "no" parameter acts as a weight (search-snippet level evidence). Others: check the vendor.
- Parameters (aspect ratio, size, quality) live either at the end of the prompt (Midjourney) or in API fields
  (OpenAI, Gemini). Do not put API fields into prose or the reverse.

## Vendor notes (as of 2026-12, version-scoped)
- **Midjourney:** docs showed V8.2 as default; the style-reference parameter (sref) works on V6+; the omni-reference parameter (oref) is documented for V7 and replaced by an
  Edit model on V8.x. Syntax is Midjourney-specific. (Official page could not be fetched; secondary evidence.)
- **OpenAI image models:** the `gpt-image-2.5` family was documented, with a `complexity` setting for dense text/layout;
  in the Responses API the mainline model may rewrite your prompt (`revised_prompt`).
  https://developers.openai.com/api/docs/guides/image-generation
- **Google image models:** Nano Banana 2.x / Pro naming; up to 14 reference images; `aspect_ratio` and `image_size`
  via `response_format`. https://aistudio.google.com/docs/image-generation
- **FLUX (BFL):** natural-language prompts, positive phrasing only, bounding boxes plus a global caption for layout.

## Video
- Transferable: shot type, subject, one clear action, setting, lighting; iterate on short clips first because longer
  or higher-resolution runs are slower and costlier. For image-to-video the input image is the first frame and
  should match the output size.
- Google's Veo 3.1 preview models were reported shut down in the Gemini API on 2026-10-22, pointing to a newer
  model; OpenAI's Sora 2 and Videos API were reported shut down on 2026-09-24. Do not recommend discontinued
  models; check availability first. https://aistudio.google.com/docs/video
- Third-party guides (not official) suggest one main camera move per shot and not restating the image in
  image-to-video. Treat as heuristics.
- Kling and Runway: no consolidated official guide was verified.

## Audio / TTS (ElevenLabs, as of 2026-12)
- Punctuation sets rhythm: ellipses add pauses and weight; capitals add emphasis.
- Features differ by model: newer models take bracketed audio tags (`[whispers]`) and IPA pronunciation, and do not
  support break tags; older models use `<break time="x.xs" />` (too many cause instability) and phoneme tags.
- Expand numbers, dates and currencies in text for smaller or faster models.
  https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices

## Not verified
Runway, Kling (official), Stability platform docs, Suno, Veo prompt guide details, OpenAI/Gemini negative-prompt stance,
and the later sections of the OpenAI and Google image pages.
