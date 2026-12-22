# IP as Logo

One Agent Skill, two styles. Turn a product brief into a **Mascot** with a recognizable personality or an **App Icon** built around a distinctive shape, material or scene. You can also ask for both styles in one batch.

## Style 1 · Mascot

![Mascot showcase with 35 simple character designs](assets/ip-as-logo-wall.webp)

A friendly character peeks in from the lower left. A few rounded shapes, two character colors and one solid background keep the expression readable at 32 × 32. Depth is subtle. This is the default for a general logo request.

```text
Use the Mascot style for a sea swimming app. Make the seal calm and curious.
```

## Style 2 · App Icon

![App Icon showcase with 40 contemporary designs in soft light](assets/ip-as-logo-app-icon-wall.webp)

Start with a strong silhouette and let light describe the material. A close-up, a diagonal sweep or a miniature landscape can all work. The palette follows the product. The 40 examples above include a folded paper plane, a glowing jellyfish and a translucent folder for a notes app.

```text
Use the App Icon style for a sea swimming app. Show a turquoise seal
swimming toward the surface through midnight blue water.
```

The rounded corners in both showcases are for display. Each generated image is a separate full-bleed square with sharp corners.

Browse the free [IP as Logo library](https://visualskills.dev/ip-as-logo) to download ready-made logos for commercial use.

## Install

Install the complete skill with the Agent Skills CLI:

```bash
npx skills@latest add s1dashu/ip-as-logo-skill
```

The installer detects the repository's root `SKILL.md`, lets you choose a supported coding agent, and installs the complete `ip-as-logo` directory, including its supporting assets. Use `--global` for a personal installation available across projects:

```bash
npx skills@latest add s1dashu/ip-as-logo-skill --global
```

## Agent compatibility

Supported agents include **Codex, Coze, Doubao, YouMind, Manus, Gemini Apps, and Replit Agent**. The agent must have a top-tier image model: preferably GPT Image 2, or Seedance 5.0 Pro, Nano Banana Pro (Gemini Image Pro), or Nano Banana 2 (Gemini Image Flash). If none is available, enable a suitable tool or provide its API key. The skill never falls back to SVG; another image model may be used only with explicit user consent, with no guarantee of equivalent quality.

## Use

Name a style or describe the result you want. Requests for a mascot or character use Mascot. Requests for an app icon use App Icon. To compare them, try the same brief in both styles.

```text
Design a logo for an offline hiking app. Show three ideas in both styles,
one Mascot and one App Icon for each idea.
```

The agent reads relevant product context when available and asks one round of questions if needed. It keeps a named subject or proposes three distinct ideas grounded in the product. By default it proposes six images and waits for approval unless you have already asked it to proceed.

- **One style** gives two independent variations of each idea. Pick just one idea to explore it across all six images.
- **Both styles** give three pairs so you can compare the same idea across styles.
- **Custom batches** follow your requested subject, count, palette and distribution.

The skill returns every result from a single draw. You can request another draw or a refinement after reviewing the images.

## Repository structure

- [SKILL.md](SKILL.md) contains the shared workflow and both generation prompts.
- [Mascot showcase](assets/ip-as-logo-wall.webp) and [App Icon showcase](assets/ip-as-logo-app-icon-wall.webp) illustrate the two styles.

## License

MIT
