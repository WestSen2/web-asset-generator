# Web Asset Generator

A standalone Kimi plugin for local favicon, PWA icon, Open Graph, and social preview generation. It uses bundled Python scripts and local fonts, with no external model calls or mandatory network access.

## Included

- `skills/web-asset-generator/SKILL.md`
- Favicon, app icon, and social image generators
- Local emoji suggestions and local-font rendering
- Image validation helpers and platform specification reference
- English metadata and a fully translated `locales/zh-CN.json`

Host-specific guidance, fixed sandbox paths, and package-install commands are not included.

## Runtime requirements

Use an existing Python 3 environment with Pillow installed. Run the read-only dependency check before generation:

```sh
python3 "${KIMI_SKILL_DIR}/scripts/check_dependencies.py"
```

No packages are installed by this plugin. If Pillow is missing, ask the user before changing an environment or installing anything.

Text generation uses a discovered local font or Pillow's default. Set `WEB_ASSET_FONT_PATH` to select an approved local font. Emoji suggestions need no extra package. Emoji rendering needs a usable local emoji font, selectable with `WEB_ASSET_EMOJI_FONT`. Missing or incompatible font support is reported instead of triggering a download.

## Install as a user-level skill

Copy `skills/web-asset-generator/` to:

```text
~/.kimi-code/skills/web-asset-generator/
```

Do not overwrite an existing customized copy without reviewing it first.

## Portable or project use

Keep `skills/web-asset-generator/` in this plugin or copy it into a project-owned skill location. Set `KIMI_SKILL_DIR` to the absolute directory containing `SKILL.md`:

```sh
export KIMI_SKILL_DIR="/absolute/path/to/web-asset-generator"
```

This portable route does not depend on a global install path. For portable user installation, copy the directory to `~/.agents/skills/web-asset-generator/`. For project installation, use `.kimi-code/skills/web-asset-generator/` or `.agents/skills/web-asset-generator/`.

Invoke `/skill:web-asset-generator`, or ask Kimi to generate icons or social sharing images from a local source.

## Examples

```sh
python3 "${KIMI_SKILL_DIR}/scripts/generate_favicons.py" \
  "/absolute/path/to/logo.png" "output/web-assets" all --validate

python3 "${KIMI_SKILL_DIR}/scripts/generate_og_images.py" \
  "output/web-assets" --text "Your tagline" --validate
```

Generated files stay in the output directory you choose. The scripts print matching HTML tags. Codebase edits are optional and require user confirmation.

## License and provenance

MIT, copyright 2025 Web Asset Generator Contributors. See `LICENSE` and `ATTRIBUTION.md` for the full license, exact upstream commit, copied resources, and local-only porting changes.
