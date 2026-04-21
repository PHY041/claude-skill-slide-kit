"""
gemini_image — generate and cache images via Gemini Nano Banana.
Cache by SHA1(prompt+model) → PNG on disk.
"""
import hashlib
import os
from pathlib import Path

CACHE_DIR = Path(__file__).parent / "assets" / "cached"
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def generate(prompt: str, model: str = "gemini-3.1-flash-image-preview",
             aspect_ratio: str = "16:9", image_size: str = "1K") -> str:
    """Return path to cached or newly-generated PNG."""
    key = hashlib.sha1(f"{model}::{aspect_ratio}::{image_size}::{prompt}".encode()).hexdigest()[:16]
    out = CACHE_DIR / f"{key}.png"
    if out.exists():
        print(f"  ↳ cached: {out.name}")
        return str(out)

    from google import genai
    from google.genai import types
    api_key = os.environ.get("GOOGLE_GENAI_API_KEY")
    if not api_key:
        raise RuntimeError("GOOGLE_GENAI_API_KEY not set")

    client = genai.Client(api_key=api_key)
    print(f"  ↳ generating ({model[:30]}...): {prompt[:60]}...")
    resp = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_modalities=["Image", "Text"],
            image_config=types.ImageConfig(
                aspect_ratio=aspect_ratio,
                image_size=image_size,
            ),
        ),
    )
    for part in resp.candidates[0].content.parts:
        if part.inline_data and part.inline_data.mime_type.startswith("image/"):
            with open(out, "wb") as f:
                f.write(part.inline_data.data)
            print(f"  ✓ saved: {out.name} ({out.stat().st_size // 1024}KB)")
            return str(out)
    raise RuntimeError("Gemini returned no image")
