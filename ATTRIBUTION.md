# Attribution

## Upstream

- Project: Web Asset Generator
- Copyright: 2025 Web Asset Generator Contributors
- License: MIT
- Repository: https://github.com/alonw0/web-asset-generator
- Source directory: `skills/web-asset-generator`
- Exact source commit: `c6d56dc54ab86eae4eeb1393d9c8cdc71ae8d1a8`
- Commit-pinned source: https://github.com/alonw0/web-asset-generator/tree/c6d56dc54ab86eae4eeb1393d9c8cdc71ae8d1a8/skills/web-asset-generator

The local source repository reported that exact commit. The upstream `LICENSE` file was copied without changing its copyright or license text.

## Files retained

This port retains `generate_favicons.py`, `generate_og_images.py`, `emoji_utils.py`, `check_dependencies.py`, the `scripts/lib/` validation package, and `references/specifications.md`. The executable bit on `check_dependencies.py` is preserved. Host-specific guidance was not packaged.

## Kimi port changes

- Generated a standalone `kimi.plugin.json` with Kimi metadata and invocation prompts.
- Rebuilt `SKILL.md` around Kimi interaction, workspace-owned output paths, and `${KIMI_SKILL_DIR}` script locations.
- Removed mandatory use of a specific question tool, fixed sandbox paths, fixed delivery directories, and external host calls.
- Removed package-install examples and system-package override flags. Dependency checks now report the existing environment without installing or downloading anything.
- Replaced network-capable emoji rendering with local-font rendering through Pillow. Emoji suggestions use the bundled keyword database.
- Added `WEB_ASSET_EMOJI_FONT` for an approved local emoji font and `WEB_ASSET_FONT_PATH` for text rendering.
- Added macOS and Windows font candidates alongside the upstream Linux candidates, with a Pillow default fallback for text.
- Fixed positional CLI parsing so image mode and emoji/suggestion mode both honor the documented output directory and icon type.
- Preserved deterministic local image generation, output validation, HTML integration guidance, and optional user-confirmed codebase edits.
- Added this attribution, `README.md`, the upstream MIT `LICENSE`, and a complete Simplified Chinese locale.

Kimi port metadata credits WestSen2, as recorded in `kimi.plugin.json`.
