---
name: "nano-banana-pro"
description: "Generate and edit images with Google's Nano Banana Pro (Gemini 3 Pro Image) at 1K/2K/4K. Use when the user asks to generate, create, edit, modify or change an image, or to alter an existing image file."
---

<!-- Source: github.com/intellectronica/agent-skills (skills/nano-banana-pro), with its scripts/generate_image.py embedded below so the skill works as a single file. -->

# Nano Banana Pro Image Generation & Editing

Generate new images or edit existing ones using Google's Nano Banana Pro API (Gemini 3 Pro Image).

## Before you start: can this environment run it?

The script needs Python (ideally `uv`), outbound network access to Google's API, and a Gemini API key.

- If the shell has no network access (common in the Claude chat app), do NOT keep retrying. Tell the user in one line, and if an image tool from a connected app is available (for example Higgsfield, Canva or Picsart generate/edit image tools), offer to use that instead.
- In Claude Code on the user's own computer, it works normally.

## Setting up the script

If `~/.claude/skills/nano-banana-pro/scripts/generate_image.py` does not exist, write the script in the "Script" section below to a local path (for example `~/.claude/skills/nano-banana-pro/scripts/generate_image.py`, or a scratch folder) and run it from there. Do not change it.

## Usage

Run the script using an absolute path (do NOT cd to the skill directory first):

**Generate new image:**
```bash
uv run /path/to/generate_image.py --prompt "your image description" --filename "output-name.png" [--resolution 1K|2K|4K] [--api-key KEY]
```

**Edit existing image:**
```bash
uv run /path/to/generate_image.py --prompt "editing instructions" --filename "output-name.png" --input-image "path/to/input.png" [--resolution 1K|2K|4K] [--api-key KEY]
```

Without `uv`: `pip install google-genai pillow` then `python3 /path/to/generate_image.py ...`.

**Important:** Always run from the user's current working directory so images are saved where the user is working, not in the skill directory. Do not read the input image first; pass it with `--input-image`.

## Resolution Options

The Gemini 3 Pro Image API supports three resolutions (uppercase K required):

- **1K** (default) - ~1024px resolution
- **2K** - ~2048px resolution
- **4K** - ~4096px resolution

Map user requests to API parameters:
- No mention of resolution → `1K`
- "low resolution", "1080", "1080p", "1K" → `1K`
- "2K", "2048", "normal", "medium resolution" → `2K`
- "high resolution", "high-res", "hi-res", "4K", "ultra" → `4K`

## API Key

The script checks for the API key in this order:
1. `--api-key` argument (use if the user provided a key in chat)
2. `GEMINI_API_KEY` environment variable

If neither is available, the script exits with an error message. Tell the user they can get a key at Google AI Studio and set `GEMINI_API_KEY`. Never write the key into files.

## Filename Generation

Generate filenames with the pattern: `yyyy-mm-dd-hh-mm-ss-name.png`

- Timestamp: current date/time, 24-hour format
- Name: descriptive lowercase text with hyphens, 1-5 words, from the user's prompt or conversation
- If unclear, use a random identifier (e.g., `x9k2`)

Examples:
- "A serene Japanese garden" → `2025-11-23-14-23-05-japanese-garden.png`
- "sunset over mountains" → `2025-11-23-15-30-12-sunset-mountains.png`

## Image Editing

When the user wants to modify an existing image:
1. Check if they provide an image path or reference an image in the current directory
2. Use `--input-image` with the path to the image
3. The prompt contains the editing instructions (e.g., "make the sky more dramatic", "remove the person", "change to cartoon style")
4. Common edits: add/remove elements, change style, adjust colours, blur background

## Prompt Handling

**For generation:** Pass the user's image description as-is to `--prompt`. Only rework it if clearly insufficient.

**For editing:** Pass editing instructions in `--prompt`.

Preserve the user's creative intent in both cases.

## Output

- Saves a PNG to the current directory (or the specified path if the filename includes a directory)
- The script prints the full path to the generated image
- Do not read the image back; tell the user the saved path (and send the file if the interface supports it)

## Script

```python
#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "google-genai>=1.0.0",
#     "pillow>=10.0.0",
# ]
# ///
"""
Generate images using Google's Nano Banana Pro (Gemini 3 Pro Image) API.

Usage:
    uv run generate_image.py --prompt "your image description" --filename "output.png" [--resolution 1K|2K|4K] [--api-key KEY]
"""

import argparse
import os
import sys
from pathlib import Path


def get_api_key(provided_key: str | None) -> str | None:
    """Get API key from argument first, then environment."""
    if provided_key:
        return provided_key
    return os.environ.get("GEMINI_API_KEY")


def main():
    parser = argparse.ArgumentParser(
        description="Generate images using Nano Banana Pro (Gemini 3 Pro Image)"
    )
    parser.add_argument("--prompt", "-p", required=True, help="Image description/prompt")
    parser.add_argument("--filename", "-f", required=True, help="Output filename (e.g., sunset-mountains.png)")
    parser.add_argument("--input-image", "-i", help="Optional input image path for editing/modification")
    parser.add_argument("--resolution", "-r", choices=["1K", "2K", "4K"], default="1K", help="Output resolution: 1K (default), 2K, or 4K")
    parser.add_argument("--api-key", "-k", help="Gemini API key (overrides GEMINI_API_KEY env var)")

    args = parser.parse_args()

    api_key = get_api_key(args.api_key)
    if not api_key:
        print("Error: No API key provided.", file=sys.stderr)
        print("Please either:", file=sys.stderr)
        print("  1. Provide --api-key argument", file=sys.stderr)
        print("  2. Set GEMINI_API_KEY environment variable", file=sys.stderr)
        sys.exit(1)

    from google import genai
    from google.genai import types
    from PIL import Image as PILImage

    client = genai.Client(api_key=api_key)

    output_path = Path(args.filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    input_image = None
    output_resolution = args.resolution
    if args.input_image:
        try:
            input_image = PILImage.open(args.input_image)
            print(f"Loaded input image: {args.input_image}")
            if args.resolution == "1K":
                width, height = input_image.size
                max_dim = max(width, height)
                if max_dim >= 3000:
                    output_resolution = "4K"
                elif max_dim >= 1500:
                    output_resolution = "2K"
                else:
                    output_resolution = "1K"
                print(f"Auto-detected resolution: {output_resolution} (from input {width}x{height})")
        except Exception as e:
            print(f"Error loading input image: {e}", file=sys.stderr)
            sys.exit(1)

    if input_image:
        contents = [input_image, args.prompt]
        print(f"Editing image with resolution {output_resolution}...")
    else:
        contents = args.prompt
        print(f"Generating image with resolution {output_resolution}...")

    try:
        response = client.models.generate_content(
            model="gemini-3-pro-image-preview",
            contents=contents,
            config=types.GenerateContentConfig(
                response_modalities=["TEXT", "IMAGE"],
                image_config=types.ImageConfig(image_size=output_resolution)
            )
        )

        image_saved = False
        for part in response.parts:
            if part.text is not None:
                print(f"Model response: {part.text}")
            elif part.inline_data is not None:
                from io import BytesIO
                image_data = part.inline_data.data
                if isinstance(image_data, str):
                    import base64
                    image_data = base64.b64decode(image_data)
                image = PILImage.open(BytesIO(image_data))
                if image.mode == 'RGBA':
                    rgb_image = PILImage.new('RGB', image.size, (255, 255, 255))
                    rgb_image.paste(image, mask=image.split()[3])
                    rgb_image.save(str(output_path), 'PNG')
                elif image.mode == 'RGB':
                    image.save(str(output_path), 'PNG')
                else:
                    image.convert('RGB').save(str(output_path), 'PNG')
                image_saved = True

        if image_saved:
            print(f"\nImage saved: {output_path.resolve()}")
        else:
            print("Error: No image was generated in the response.", file=sys.stderr)
            sys.exit(1)

    except Exception as e:
        print(f"Error generating image: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```