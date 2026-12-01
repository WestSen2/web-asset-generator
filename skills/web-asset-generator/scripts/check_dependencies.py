#!/usr/bin/env python3
"""Check the existing local runtime without installing or downloading anything."""

import os
from pathlib import Path
import sys


TEXT_FONT_CANDIDATES = (
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:\\Windows\\Fonts\\arialbd.ttf",
)

EMOJI_FONT_CANDIDATES = (
    "/System/Library/Fonts/Apple Color Emoji.ttc",
    "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",
    "C:\\Windows\\Fonts\\seguiemj.ttf",
)


def first_existing(env_name, candidates):
    configured = os.environ.get(env_name)
    if configured and Path(configured).is_file():
        return configured
    return next((path for path in candidates if Path(path).is_file()), None)


def check_dependencies():
    """Report required and optional local capabilities and return an exit code."""
    print("=" * 70)
    print("Web Asset Generator - Local Dependency Check")
    print("=" * 70)

    version = sys.version_info
    python_ok = version >= (3, 6)
    print(f"Python: {version.major}.{version.minor}.{version.micro} ({'OK' if python_ok else 'too old'})")

    try:
        import PIL
        from PIL import Image, ImageDraw, ImageFont  # noqa: F401
        pillow_ok = True
        print(f"Pillow: {PIL.__version__} (OK)")
    except ImportError:
        pillow_ok = False
        print("Pillow: unavailable")
        print("Image generation cannot run in this Python environment.")
        print("Ask the user before changing environments or installing packages.")

    text_font = first_existing("WEB_ASSET_FONT_PATH", TEXT_FONT_CANDIDATES)
    emoji_font = first_existing("WEB_ASSET_EMOJI_FONT", EMOJI_FONT_CANDIDATES)

    print(f"Text font: {text_font or 'Pillow default fallback'}")
    print("Set WEB_ASSET_FONT_PATH to use a specific approved local font.")
    print(f"Emoji font: {emoji_font or 'not found'}")
    print("Set WEB_ASSET_EMOJI_FONT to use a specific approved local emoji font.")
    print("Emoji suggestions use the bundled local keyword database.")
    print("This check performs no installs, network requests, or file writes.")

    required_ok = python_ok and pillow_ok
    print(f"Required runtime: {'OK' if required_ok else 'unavailable'}")
    return 0 if required_ok else 1


if __name__ == "__main__":
    sys.exit(check_dependencies())
