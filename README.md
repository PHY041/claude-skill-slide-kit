# slide_kit

**Write editable `.pptx` decks in Python. 17 slide types, 4 themes, real charts, Gemini-powered diagrams.**

Outputs native PowerPoint / Keynote files — no HTML, no locked images, everything editable after generation.

```python
from slide_kit import build_deck

SLIDES = [
    ("cover",     {"kicker": "2026", "h1_line1": "Hello", "h1_line2_accent": "world.", "lede": "..."}),
    ("problem",   {"kicker": "01", "title_line1_segs": [("The thing is ", "text"), ("broken", "accent")], ...}),
    ("bar_chart", {"title": "Market size", "categories": ["A", "B"], "values": (60, 107), ...}),
    ("closing",   {"headline": "...", "contact": "..."}),
]
build_deck(SLIDES, theme_key="vc_clean", output_path="deck.pptx")
```

→ [Demo pitch deck](#) (11 slides) · [Demo academic deck](#) (10 slides with Gemini diagram)

---

## Why

Most AI presentation tools output **pretty but locked** HTML or bloated slides you can't modify. `slide_kit` is the opposite: every element is a native PowerPoint shape, chart, or table — open in Keynote, change anything.

Built for:
- Founders writing pitch decks fast
- Researchers turning papers into defense / conference decks
- Anyone who wants **programmatic control** over `.pptx` output

## Install

```bash
pip install python-pptx
# Optional: for AI-generated concept diagrams
pip install google-genai
export GOOGLE_GENAI_API_KEY="..."
```

Clone:

```bash
git clone https://github.com/PHY041/claude-skill-slide-kit.git
cd claude-skill-slide-kit
python3 examples/demo_pitch.py        # → output/Demo_Pitch.pptx
python3 examples/demo_academic.py     # → output/Demo_Academic.pptx
```

## The 17 slide types

| Structural          | Pitch-deck                | Academic             | Universal       |
| ------------------- | ------------------------- | -------------------- | --------------- |
| `cover`             | `problem`                 | `method_diagram`     | `bar_chart`     |
| `section_header`    | `why_now`                 | `results_table`      | `quote`         |
| `closing`           | `bento_features`          | `references`         |                 |
|                     | `moat_columns`            |                      |                 |
|                     | `matrix_2x2`              |                      |                 |
|                     | `stats_grid`              |                      |                 |
|                     | `timeline`                |                      |                 |
|                     | `team`                    |                      |                 |
|                     | `ask`                     |                      |                 |

See `docs/SLIDE_WORKFLOW.md` for each type's content schema.

## Themes

| Theme              | Vibe                           | Best for                     |
| ------------------ | ------------------------------ | ---------------------------- |
| `vc_clean`         | White bg, navy blue accent     | Investor pitch, B2B sales    |
| `academic_minimal` | White bg, Georgia serif        | Conference, defense, seminar |
| `research_dark`    | Navy bg, cyan + orange accent  | Tech talks, ML papers        |
| `editorial`        | Cream bg, red accent, serif    | Brand story, magazine-style  |

## Asset decision matrix (chart / image / shape?)

| Content             | Tool                        | Why                              |
| ------------------- | --------------------------- | -------------------------------- |
| Precise numbers     | `bar_chart`                 | Native `.pptx` Chart (editable)  |
| 2×2 positioning     | `matrix_2x2`                | Shapes, precise placement        |
| Process / pipeline  | `method_diagram` with steps | Boxes + arrows, editable         |
| Concept / research  | `method_diagram` with image | **Gemini Nano Banana** generates |
| Team photos / UI    | User uploads                | Never generate — trust breaks    |

## Gemini concept diagrams

When the content needs a technical/architectural illustration (not data), use `gemini_image.generate()` to produce a PNG with **accurate text labels** (Nano Banana Pro is SOTA at text-in-image):

```python
from gemini_image import generate as gen_image
img = gen_image(
    "Clean technical diagram: LLM Agent center with 4 tools arranged around it. "
    "Flat vector, navy + cyan palette, white background, 16:9."
)
# then pass to slide: ("method_diagram", {..., "image_path": img})
```

Results are SHA1-cached in `assets/cached/` so repeated runs don't re-bill the API.

## File structure

```
claude-skill-slide-kit/
├── kit/
│   ├── slide_kit.py      ← 17 slide types + 4 themes + build_deck()
│   └── gemini_image.py   ← Gemini Nano Banana helper (optional)
├── examples/
│   ├── demo_pitch.py     ← 11-slide investor pitch
│   └── demo_academic.py  ← 10-slide research deck + Gemini diagram
└── docs/
    └── SLIDE_WORKFLOW.md ← decision matrix + taxonomy + workflow
```

## Design principles

1. **Every output is editable** — shapes, charts, tables. No rasterized slides (except explicit `method_diagram` Gemini image).
2. **Content is a Python dict**, never a template placeholder — full programmatic control.
3. **Ghost-deck test**: titles alone must tell the argument. See `docs/SLIDE_WORKFLOW.md`.
4. **Asset-first thinking**: before generating anything, ask "can a chart or shape do this?"
5. **Theme is a recoloring layer** — swap theme_key to change look without touching content.

## Contributing

Open an issue or PR. Most useful contributions:

- **New slide types** — add a `build_foo()` function in `slide_kit.py`, register in `SLIDE_TYPES`.
- **New themes** — add a dict to `THEMES`.
- **New chart types** — `line_chart`, `pie_chart` are welcome.
- **Localization helpers** — Chinese/Japanese font fallbacks especially.

## License

MIT — do what you want, but attribution appreciated.

## Related work

- [`html-ppt-skill`](https://github.com/lewislulu/html-ppt-skill) — HTML-based (non-editable) alternative
- [`anthropics/skills`](https://github.com/anthropics/skills) — official Anthropic pptx skill (lower-level primitives)
- [`icip-cas/PPTAgent`](https://github.com/icip-cas/PPTAgent) — LLM-driven deck generator (academic)

---

Built while trying to do an actual pitch and realizing every tool got the fundamentals wrong.
