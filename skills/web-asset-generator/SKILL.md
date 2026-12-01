---
name: web-asset-generator
description: Generate local favicon, PWA icon, Open Graph, and social sharing assets from logos, images, text, or emoji. Use when users need browser icons, mobile home-screen icons, social preview images, validation, or matching HTML metadata. Runs deterministic local Python tooling without external model calls or mandatory network access.
---

# Web Asset Generator

Create web asset packages with the bundled Python scripts. Keep source files and generated output in the user's workspace.

## Set the skill directory

Set `KIMI_SKILL_DIR` to the directory containing this `SKILL.md`, using its actual installed or portable location:

```sh
export KIMI_SKILL_DIR="/absolute/path/to/web-asset-generator"
```

The commands below use `${KIMI_SKILL_DIR}` and `python3`.

## Gather only missing requirements

Determine:

- Asset scope: favicons, app icons, social images, or all three.
- Source: logo, existing image, text, emoji, or logo plus text.
- Output directory.
- Text, colors, and target platforms when relevant.

Use Kimi's available question UI when it exists, or ask concise plain-text questions. Do not make a specific interaction tool mandatory. If the request is already clear, proceed without another question.

## Check the existing environment

```sh
python3 "${KIMI_SKILL_DIR}/scripts/check_dependencies.py"
```

Pillow is required for image generation. Emoji suggestions use the bundled local database. Emoji rendering uses a local emoji font and does not fetch font or image data.

Do not install packages automatically. If a dependency or usable font is missing, explain the limitation and ask how the user wants to proceed. Use only an environment and package-management process the user approves. Never use system-package override flags or run a remote install script.

## Generate favicons and app icons

From a local logo or image:

```sh
python3 "${KIMI_SKILL_DIR}/scripts/generate_favicons.py" \
  "/absolute/path/to/logo.png" "output/web-assets" all --validate
```

Use `favicon` or `app` instead of `all` to narrow the output.

Generated files:

- `favicon-16x16.png`, `favicon-32x32.png`, `favicon-96x96.png`
- `favicon.ico`
- `apple-touch-icon.png`
- `android-chrome-192x192.png`, `android-chrome-512x512.png`

### Emoji icons

Get deterministic suggestions from the local keyword database:

```sh
python3 "${KIMI_SKILL_DIR}/scripts/generate_favicons.py" \
  --suggest "coffee shop" "output/web-assets" all
```

Generate from the selected emoji:

```sh
python3 "${KIMI_SKILL_DIR}/scripts/generate_favicons.py" \
  --emoji "☕" --emoji-bg "#F5DEB3" "output/web-assets" all --validate
```

Emoji rendering depends on local font support. Set `WEB_ASSET_EMOJI_FONT` to an approved local font file when automatic discovery does not find one. If the platform font cannot be rendered by Pillow, report that limitation rather than downloading an alternative.

## Generate Open Graph and social images

From an existing image:

```sh
python3 "${KIMI_SKILL_DIR}/scripts/generate_og_images.py" \
  "output/web-assets" --image "/absolute/path/to/source.png" --validate
```

From text with an optional logo:

```sh
python3 "${KIMI_SKILL_DIR}/scripts/generate_og_images.py" \
  "output/web-assets" \
  --text "Your concise tagline" \
  --logo "/absolute/path/to/logo.png" \
  --bg-color "#4F46E5" \
  --text-color "#FFFFFF" \
  --platforms all \
  --validate
```

Platforms can be `all`, `facebook`, `twitter`, or `square`.

Generated files:

- `og-image.png`: 1200 x 630
- `twitter-image.png`: 1200 x 675
- `og-square.png`: 1200 x 1200

Text rendering uses local fonts. Set `WEB_ASSET_FONT_PATH` to an approved local font when platform discovery is unsuitable. Identical inputs and the same local environment produce the same files without a network service or external model.

## Validate before delivery

Use `--validate` for production assets and whenever the user asks about dimensions, file size, formats, or contrast. Inspect the actual generated files and report validation warnings rather than claiming universal platform compliance.

The checks cover:

- Expected image dimensions and square icon shapes.
- PNG or ICO output formats.
- File-size guidance for icons.
- Platform file-size limits and dimensions for social images.
- Contrast for supported text and background color inputs.

See [references/specifications.md](references/specifications.md) for size tables and integration details. Platform requirements can change, so treat bundled limits as the shipped rules rather than a live compliance service.

## Provide HTML integration

The scripts print basic tags. Present them with paths that match the user's public asset directory.

```html
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="/android-chrome-192x192.png">
<link rel="icon" type="image/png" sizes="512x512" href="/android-chrome-512x512.png">

<meta property="og:image" content="https://example.com/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Describe the image">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://example.com/twitter-image.png">
<meta name="twitter:image:alt" content="Describe the image">
```

Replace example origins and alt text with real values. Production social metadata should use absolute HTTPS URLs. Add page title, description, canonical URL, and other metadata when the user requests them.

## Optional codebase integration

Offer integration after generation, but do not require it.

1. Ask whether the user wants the tags added to a project file.
2. If yes, identify the framework and target file using local project evidence.
3. Read the target and show the exact proposed change.
4. Edit only after user confirmation, and only in the approved file.
5. Re-read or otherwise verify the edited section.

Typical targets include `index.html`, a framework layout, or a metadata export. Do not assume a framework from a filename alone.

## Delivery checklist

- Return the generated files or their accessible output directory.
- Summarize dimensions and validation results.
- Provide the matching HTML or framework metadata.
- Explain any missing optional font support.
- Remind the user to deploy assets before testing public social previews.
- Suggest platform preview tools only as optional follow-up, never as a required network step.

Do not copy files to fixed sandbox directories, invoke another AI product, or perform network uploads as part of generation.
