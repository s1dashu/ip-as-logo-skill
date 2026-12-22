---
name: ip-as-logo
description: Create original square logos in two styles, Mascot for simple personified IP characters and App Icon for luminous contemporary app artwork with soft dimensional depth. Use for product branding, mascot design, and app icon concepts, from a named subject or an open product brief.
---

# IP as Logo

## Choose a style

Choose one style per candidate before proposing subjects. Respect the user's choice and reuse it for follow-up draws.

- **Style 1 · Mascot** (吉祥物) is the original default for character, IP and unspecified logo requests. Create a compact, calm, friendly character with a dominant lower-left silhouette.
- **Style 2 · App Icon** (应用图标, 轻拟物, V2) is for contemporary app icons, softly dimensional objects, animals, symbols and scenes. Use this for an app icon request unless the user specifically wants a mascot.
- A subject can work in either style. A seal mascot peeks up from the lower left. A swimming seal can sweep diagonally across a deep blue App Icon. For an ambiguous request, mention your choice in the proposal so the user can redirect it.
- If the user requests both styles, pair the same three product ideas across the styles by default, one Mascot and one App Icon per idea. Label the style of every candidate. Apply only its own style section and prompt.

## Shared workflow

1. Identify the requested style, subject, product and any explicit constraints. Do not require a color-mode choice.
2. For open subjects in a product repository, inspect relevant read-only context first. Look for the product purpose, audience and personality in the README, product docs, manifest or design tokens.
3. When product context is insufficient, ask one consolidated round of background questions covering what the product does, who it serves, and how it should feel. Do not start a second background questionnaire. Continue with the best supported interpretation after the answer.
4. Once context is sufficient, always present three concise directions before generation and explicitly propose generating six independent candidates in one batch. Do not generate until the user agrees, unless the current request already explicitly authorizes six outputs or asks the agent to proceed without another confirmation.
5. Choose the three proposed directions deliberately:
   - When the user explicitly specifies an IP subject, keep that subject and propose three distinct design treatments based on silhouette treatment, secondary color region, defining feature, or personality emphasis.
   - When the user does not specify an IP subject, propose three genuinely different IP subjects or metaphors. Tie each one to a different product attribute or brand promise; do not return three arbitrary animals with no rationale.
6. Interpret the user's response exactly:
   - If the user accepts three directions and six images, generate two independent variants per direction, labeled `A1`, `A2`, `B1`, `B2`, `C1`, and `C2`.
   - If the user selects one direction and six images, generate six controlled variants labeled `A1` through `A6`.
   - If the user rejects the proposed quantity, directions, or distribution, follow the user's replacement instructions without arguing for the default.
7. Use the selected style’s composition, color and prompt rules for each candidate. Keep the product brief and required cues consistent across variants.
8. Before generation, require a top-tier image model: prefer GPT Image 2; also support Seedance 5.0 Pro, Nano Banana Pro (Gemini Image Pro), or Nano Banana 2 (Gemini Image Flash). If none is available, ask the user to enable a suitable tool or provide its API key. Never fall back to SVG generation. Use another available image model only with the user's explicit consent, and warn that its quality may not match the recommended models. Do not fabricate generated results.
9. If the runtime supports subagents, parallelize the six independent candidates up to the available concurrency. Give every subagent the same product brief, shared constraints, and one assigned direction or variant; run remaining candidates in subsequent waves when capacity is limited. If subagents are unavailable, generate the candidates through separate image-generation calls or jobs.
10. Honor supplied colors and reserve a supplied background palette for backgrounds unless the user also assigns subject colors.
11. Generate each candidate as a separate full-resolution, full-bleed square PNG with sharp canvas corners. Never ask the model for a grid, mask or presentation sheet. Do not use previous candidates as references when testing prompt-only reproducibility.
12. Treat each batch as a one-pass creative draw. Generate every requested candidate once, then preserve and deliver every returned result as-is. Do not inspect outputs to block delivery, classify them as recommended or non-recommended, retry them automatically, or repair them with post-processing.
13. Label and present all results together. Include style, direction, rationale, composition, prompt and colors, dimensions and saved paths when available. For Mascot, also name the assigned corner and color relationship. Generate refinements only on request.

Propose each direction in one line with the subject, its product connection and defining silhouette. End with the quantity and distribution you propose.

## Style 1 · Mascot

See the [Mascot showcase](assets/ip-as-logo-wall.webp) for examples of silhouette and framing. Apply the following character, color, composition and generator rules only to Mascot. Keep every candidate recognizable at `32 × 32`.

### Complexity budget

- Build one dominant continuous outer silhouette from roughly `4–7` large basic geometric shapes. Merge or delete any shape that does not carry identity, expression, or recognition.
- Use at most one species-defining feature: for example, one large pouch beak, one pair of curled horns, or one broad visor.
- Use at most two broad internal color regions corresponding to the two IP base colors. Keep the face to two small eyes by default. Omit the mouth unless the character reads as lifeless or unrecognizable without it; when a mouth is used, make it one tiny, short, neutral mark rather than a wide smile. Omit eyebrows, highlights, nostrils, texture, outlines, and decorative marks unless essential for recognition.
- Remove repeated feathers, scales, fur tufts, armor plates, buttons, screws, numbers, labels, and other illustrative detail.
- Make reduction, confidence, and restraint the decisive qualities. The character should feel friendly through proportion and posture rather than exaggerated cuteness: favor a large calm head, compact proportions, small widely spaced eyes, and a neutral or quietly content expression.
- Avoid sticker, blind-box, emoji, and children's-app styling: no blush marks, sparkles, open grins, tongues, tears, winks, or exaggerated emotions unless the user explicitly asks for them.
- Require a readable black silhouette and recognizability at `32 × 32`. If a feature disappears or becomes noise at that size, enlarge, merge, or remove it.

### Shape language and composition

- Use thick, weighty contours and broad color masses.
- Construct the silhouette from a few geometric primitives, such as circles, rounded rectangles, and straight edges, with one consistent family of corner radii, as if drawn with a compass and ruler rather than freehand.
- Create tension through contrast: pair broad soft curves with at least one long straight edge, flat cut, or crisp tangent where it suits the subject, such as a flat-topped head, a straight cheek line, or a squared body. Avoid silhouettes made only of uniform bumps and blobs.
- Forbid needle-like points, pointed beaks, thin antennae, thin smiles, narrow gaps, and acute flame or feather tips. Corners may be firm and precise, but every exterior tip must stay blunt rather than spiky or fragile.
- Show both members of paired identifying features, such as ears, horns, wings, gills, or bells.
- Show the character upright and emerging from the lower-left corner, filling about `85–95%` of the canvas so the IP remains visually dominant.
- Cropping at the bottom or left side is welcome when it strengthens the sense of emerging from that corner, but do not prescribe exact edge contact or a fixed crop.
- Never center or bottom-center the character unless the user explicitly requests it.
- Preserve both members of paired identifying features within the visible composition.
- Keep the artwork upright; never rotate the canvas or tilt the main mark without an explicit request.

### Simplicity and visual treatment

- Start from large, clean semantic shapes and the strongest possible simple silhouette. The character should be understood immediately, before any internal feature is noticed.
- Prefer fewer, larger, softer forms over extra definition. Do not add a feature merely to explain anatomy or material.
- Keep facial marks tiny, simple, and subordinate. Do not add glossy hotspots or detailed cavity rendering to eyes, mouths, noses, or other small features.
- Keep the named background color visually solid and uniform, without scenery, texture, halo, vignette, or lighting variation.
- Ask for the subtle dimensional effect only with the single sentence used in the Prompt skeleton. Do not expand it into numerical strength or instructions for gradients, highlights, or shadows. Incidental gradients, shading, or mild dimensionality returned by the generator are acceptable and must not trigger filtering or retrying.
- Keep the requested visual direction graphic and simple rather than asking for clay, inflatable, plastic, plush, toy-like, or photorealistic rendering.

### Color and canvas

- Default to exactly three semantic colors in the complete image: exactly two IP base colors plus exactly one background color.
- Choose the two IP colors from the product context, subject identity, intended personality, and user request. Organize both into broad purposeful masses; reuse one for facial marks and keep the other in one continuous defining region rather than scattering decorative fragments.
- Derive all three colors from one explicit color relationship instead of picking them independently. Choose one per candidate and name it in the prompt and report:
  - `tonal`: background, main body, and secondary region all come from one hue family at clearly different lightness levels, such as a pale blue character with deep navy marks on a muted cobalt background.
  - `neutral-on-color`: the main body is a refined neutral such as warm white, soft gray, or ink, and the secondary region and facial marks use a deep tone of the background hue.
  - `muted-contrast`: the main body uses a restrained hue opposite the background with a large lightness gap, and the secondary region and facial marks use a deep near-neutral.
- Keep a large lightness difference between the main body and the background in every relationship. Do not default to cream or off-white bodies; across a batch, use a near-white body in at most one third of the candidates.
- Choose the background freely for the context or from a user-supplied palette. Unless the user asks for vivid color, gently mute the background by lowering its saturation a little; keep it clearly chromatic and intentional rather than vivid, gray, or muddy. Historical palettes and examples are suggestions only, never an allowlist or mandatory default palette.
- Preserve clear visual separation between the dominant IP silhouette, its facial marks, and the background. If a user-supplied background causes weak separation, adjust the subject colors first rather than replacing the requested background.
- Across a batch, vary the color relationships deliberately instead of repeating the same neutral-heavy combination.
- Treat the two character colors as semantic color families. Incidental tonal variation within either family does not invalidate an output.
- Name the intended solid background color directly. Ask for it to fill every open area and the unoccupied corners while the assigned emergence corner is occupied by the character. Do not use image-mode terms such as `opaque`, `alpha`, or `transparency` in the generation prompt.
- Generate a direct `1:1` square with square outer corners. Request approximately `1536 × 1536`; accept and preserve a native `1254 × 1254` result when that is the service output limit. Never resample merely to reach the requested number.

### Prompt skeleton

#### Route constraints by generator capability

Determine the available image model and its actual tool schema from runtime metadata, configured provider documentation, or an explicit user statement. Do not guess a model or invent unsupported parameters.

Describe the requested visual as an image only. Never tell the image generator that the image is a `logo`, `brand mark`, `app icon`, `icon asset`, or intended for any of those uses. Do not prepend use-case or asset-type scaffolding that reveals such a use. This rule applies only to the generation prompt; the surrounding user conversation and Skill name may still describe the broader project.

- For modern instruction-following image models such as GPT Image 2, Nano Banana Pro, Nano Banana 2, and Seedance 5.0 Pro, keep the complete positive prompt and express the minimal exclusions as the natural-language `Constraints:` line inside the main prompt. Do not create a separate negative-prompt payload for these models.
- For an older model or runtime that explicitly exposes a dedicated parameter such as `negative_prompt`, keep every positive prompt line unchanged and deliver the minimal exclusions through that dedicated parameter in the syntax required by the available adapter. Omit the natural-language `Constraints:` line from the main prompt to avoid duplicating the same exclusions in both channels.
- For an older model without a dedicated negative-prompt parameter, follow its documented prompt format. When only one prompt string is available, retain the concise natural-language `Constraints:` line.
- Record the model or provider, the detected constraint-delivery mode (`main-prompt constraints` or `dedicated negative parameter`), and the exact constraint text or payload in the generation report.

When a dedicated legacy negative-prompt parameter is available, adapt this minimal payload to its required syntax:

```text
text, watermark, borders, frames, cards, presentation masks, extra subjects, scenery, thin fragile lines, sharp tips, photorealistic materials, strong three-dimensional rendering, external cast shadows
```

For modern instruction-following models and single-prompt interfaces, use the following complete prompt:

```text
Create one complete full-bleed 1:1 square image.
Background: fill the entire square with solid <background>. Keep <background> visible in every open area and in the corners not occupied by the character; the assigned emergence corner must be occupied by the character.
Subject: place one extremely simplified <subject> IP character on the background, reduced to one confident continuous silhouette and one defining feature. It feels calm and quietly friendly, not childish.
Complexity: use only 4–7 large basic shapes and at most two broad internal color regions. Use two small, widely spaced eyes and no mouth unless the character reads as lifeless without one; any mouth is one tiny short neutral mark, never a wide smile. Remove every nonessential line, outline, anatomical detail, texture, and decoration. Keep the character readable at 32 × 32.
Color behavior: use exactly three semantic colors in the complete image: <main body color> and <secondary color> for the character plus the <background> background, related as <color relationship description>. Organize both character colors into broad purposeful masses and reuse the secondary color for facial marks. Keep a large lightness difference between the character body and the background. Unless the user asks for vivid color, keep the background gently muted and restrained while remaining clearly chromatic, clean, and intentional rather than gray or muddy.
Composition: keep the character upright and emerging from the lower-left corner, filling about 85–95% of the square so it remains visually dominant. Cropping at the bottom or left side is welcome when it strengthens the corner emergence. Preserve both paired identifying features. Never center or bottom-center the character.
Style: make reduction, confidence, and restraint the strongest qualities; the character is friendly through proportion, not through exaggerated cuteness. Construct the silhouette from a few geometric primitives — circles, rounded rectangles, and straight edges — with one consistent family of corner radii, as if drawn with a compass and ruler. Pair broad curves with at least one long straight edge or flat cut so the form has tension rather than looking like a soft blob. Use compact proportions, thick weighty forms, and an ultra-clean graphic treatment. Prefer one clear shape over several explanatory details. Add an extremely, extremely subtle, almost imperceptible sense of depth through a barely-there neo-skeuomorphic treatment.
Finish: show only the character on the full-canvas background, with clean surfaces and normal square outer corners.
Constraints: Use no text or watermark. Add no borders, frames, cards, or presentation masks. Include one character only, with no extra subjects or scenery. Use no fragile lines, sharp spiky tips, unnecessary outlines, tiny details, or decorative marks. Add no blush marks, sparkles, open grins, tongues, or exaggerated emotions. Add no photorealistic material, dramatic bevel, glossy hotspot, deep occlusion, extrusion, strong three-dimensional rendering, or external cast shadow. Keep the background solid and uniform, with no texture, vignette, or lighting variation.
```

## Style 2 · App Icon

The [App Icon showcase](assets/ip-as-logo-app-icon-wall.webp) contains 40 examples of framing, lighting and material. Use it as visual guidance. Choose colors freely for the product and keep the showcase grid and rounded masks out of individual outputs.

Use the product to decide what the viewer should recognize at 32 × 32. Preserve a specified subject. Otherwise give each direction a distinct visual idea, such as a familiar tool, a living subject, a simple landscape or an abstract symbol that shows how the product works.

- Describe one dominant gesture with a few broad planes. Choose the view that makes it readable, from a centered object to an edge-cropped close-up, a diagonal sweep or a scene that fills the square. Vary the framing across directions.
- Choose the background and subject colors for each brief. Keep local contrast where shapes meet. Color count, saturation and hue relationships are open. Vary palettes across a batch.
- Shape the light around the material. Use a broad soft light, controlled gradients, a small reflected color and a selective edge highlight. For translucent layers, identify what remains visible through the front layer. Keep the silhouette stronger than the rendering.
- Keep faces, corner placement and subject proportions optional. This style uses its own app icon prompt, including the intended use. Skip the Mascot prompt and its exclusions.

### App Icon prompt

Substitute the product, background color and subject description. For a real product, drop “fictional” and supply its actual purpose. Describe the subject’s pose, crop, colors and material in the subject slot.

```text
Create one original contemporary premium mobile app icon for this fictional startup. The brief is context only. Square 1:1 PNG. Solid full-bleed <background color> all the way through four sharp square corners, no outer icon tile, no rounded canvas, frame, lettering, watermark, mockup or presentation.
<product>. <subject description>.
Make the silhouette unmistakable at 32px. A few immaculate generous shapes, decisive arcs and crisp tangencies. Airy luminous depth, broad soft directional illumination, subtle color bounce, controlled gradients and one exquisite edge highlight. Preserve decisive local contrast. Restrained 2.5D graphic design. No vintage skeuomorphism, grain, busy textures, clutter or extra marks.
```

### Example briefs

| Product | Background | Subject description |
| --- | --- | --- |
| Airpost, a unified email inbox | clear sky blue | A folded snow-white envelope tilted upward, a broad V-shaped flap, a yellow unread dot overlapping the upper right and an aqua shadow inside the folds |
| Waxcut, a vinyl sample slicer for beatmakers | persimmon orange | A near-black violet vinyl record cropped at bottom and right, one acid yellow label, a wedge of spectral sheen and an ivory tonearm entering from upper left, seen from above |
| Quiet.md, a local-first notes app | pale periwinkle | A sky-blue folder with a raised left tab and three white pages. The page edges remain visible as soft diagonal bands through the curved glass pocket |

## Delivery behavior

- Treat generation as a stochastic draw, not a conformance test.
- Generate the requested number of independent candidates once and deliver every returned image.
- Do not inspect or report alpha, transparency, or background mode by default.
- Do not block delivery, rank candidates as compliant or non-compliant, mark them as recommended or non-recommended, or automatically retry any result because of its background, colors, detail, composition, gradient, shading, or dimensionality.
- Do not post-process a result to make it appear more compliant. If the user later requests another direction or replacement, generate a new independent candidate in response to that explicit request.
