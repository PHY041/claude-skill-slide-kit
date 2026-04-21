"""
Demo pitch deck — 11 slides, vc_clean theme.
Run: python3 demo_pitch.py
Output: output/Demo_Pitch.pptx
"""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, "..", "kit"))
from slide_kit import build_deck

SLIDES = [
    ("cover", {
        "logo": "A",
        "kicker": "ACME · SEED ROUND · 2026",
        "h1_line1": "The simplest way",
        "h1_line2_accent": "to ship editable decks.",
        "lede": "slide_kit · 17 slide types · 4 themes · zero design skills needed",
        "chips": [("OPEN SOURCE", "FFFFFF", "text"),
                  ("MIT LICENSE", "accent", "bg"),
                  ("100+ USERS", "positive", "bg")],
    }),
    ("problem", {
        "watermark": "01",
        "kicker": "01 · PROBLEM",
        "title_line1_segs": [("AI decks are ", "text"), ("generic", "accent")],
        "title_line2": "and can't be edited.",
        "lede": "Most AI tools output pretty-but-locked HTML, or bloated slides you can't modify in Keynote/PowerPoint.",
        "cards": [
            ("3.2×", "time to clean up AI-generated decks vs write from scratch"),
            ("87%", "of users abandon AI deck tools after trial week"),
            ("$0",   "the right price for slide primitives in 2026"),
        ],
    }),
    ("why_now", {
        "watermark": "02",
        "kicker": "02 · WHY NOW",
        "title": "Three forces converging.",
        "lede": "AI just got good enough at generating content, but slide craft lagged behind.",
        "forces": [
            ("LLMs", "Reliable content gen",
             "Claude/GPT/Gemini now write coherent deck outlines. The bottleneck moved to layout."),
            ("PPTX", "Rediscovered format",
             "Enterprise still lives in .pptx. HTML decks can't replace Keynote in board meetings."),
            ("AGENTS", "Agentic workflows",
             "Developers want to call deck-building from code, not click around a UI."),
        ],
    }),
    ("bento_features", {
        "kicker": "03 · PRODUCT",
        "title": "A library, not a UI.",
        "flagship": {
            "badge": "FLAGSHIP",
            "title": "17 composable slide types",
            "body": "cover · problem · why_now · bento · moat · matrix_2x2 · bar_chart · stats_grid · timeline · team · ask · quote · method_diagram · results_table · references · section_header · closing",
        },
        "sub": [
            ("THEME", "4 themes",
             "vc_clean / academic / research_dark / editorial."),
            ("GEMINI", "AI images",
             "Nano Banana for concept diagrams."),
            ("PYTHON", "90 lines",
             "Typical deck script, zero deps beyond python-pptx."),
        ],
    }),
    ("moat_columns", {
        "kicker": "04 · DIFFERENTIATORS",
        "title": "Why this exists.",
        "cards": [
            ("01", "Editable output",
             "Every slide is native .pptx — shapes, text, charts. Open in Keynote, change anything."),
            ("02", "Real charts",
             "bar_chart / stats_grid use python-pptx Chart objects. Double-click the data, edit live."),
            ("03", "AI where it helps",
             "Gemini generates concept diagrams; everything else stays vector + editable."),
        ],
    }),
    ("matrix_2x2", {
        "kicker": "05 · LANDSCAPE",
        "title": "Editability × control.",
        "x_axis": ("locked output", "fully editable"),
        "y_axis": ("no code control", "programmatic"),
        "competitors": [
            {"name": "Gamma",          "x": 0.25, "y": 0.15},
            {"name": "Beautiful.ai",   "x": 0.30, "y": 0.20},
            {"name": "Canva",          "x": 0.40, "y": 0.10},
            {"name": "python-pptx raw","x": 0.90, "y": 0.95},
            {"name": "slide_kit",      "x": 0.90, "y": 0.75, "is_us": True},
        ],
    }),
    ("bar_chart", {
        "kicker": "06 · MARKET",
        "title": "$60B+ TAM across adjacent categories.",
        "subtitle": "2030 projected TAM · USD billions",
        "categories": ["Presentation\nSoftware",
                       "AI Content\nGeneration",
                       "Business\nProductivity",
                       "Design\nTools"],
        "values": (28, 60, 95, 40),
        "series_name": "TAM ($B)",
        "source": "Sources: Grand View Research · Statista · McKinsey (2025)",
    }),
    ("stats_grid", {
        "kicker": "07 · TRACTION",
        "title": "Early signals.",
        "stats": [
            ("100+", "GitHub stars",    "first 2 weeks"),
            ("4",    "example decks",   "business + academic"),
            ("17",   "slide types",     "and growing"),
            ("MIT",  "license",         "use anywhere"),
        ],
    }),
    ("timeline", {
        "kicker": "08 · ROADMAP",
        "title": "What's next.",
        "milestones": [
            ("v0.1",  "Open-source release · 17 types · 4 themes"),
            ("v0.2",  "Line + pie charts · photo placeholders"),
            ("v0.3",  "CLI: `slidekit build deck.yaml`"),
            ("v1.0",  "Web playground · community themes"),
        ],
    }),
    ("ask", {
        "kicker": "09 · HOW TO HELP",
        "title_prefix": "We're at ",
        "title_accent": "v0.1",
        "title_suffix": " — try it today.",
        "uses": [
            ("50%", "Contribute",   "Add slide types, open PRs, report bugs"),
            ("30%", "Share",         "Star the repo, tell your team, blog posts"),
            ("20%", "Feedback",     "Join Discussions with ideas + decks built"),
        ],
        "milestone": "Repo: github.com/PHY041/claude-skill-slide-kit",
        "footer_note": "MIT license · Python 3.10+ · python-pptx ≥ 1.0",
    }),
    ("closing", {
        "eyebrow": "SHIP ACTUAL SLIDES",
        "headline": "Editable is the killer feature.",
        "sub": "Everything else is just pixels.",
        "contact": "github.com/PHY041/claude-skill-slide-kit",
        "attribution": "MIT License · Contributions welcome",
    }),
]


if __name__ == "__main__":
    out_dir = os.path.join(_here, "..", "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "Demo_Pitch.pptx")
    build_deck(SLIDES, theme_key="vc_clean", output_path=out,
               variant="clean",
               author="slide_kit · github.com/PHY041/claude-skill-slide-kit")
    print(f"✓ {out}")
