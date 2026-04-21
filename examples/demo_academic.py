"""
Demo academic deck — 10 slides, academic_minimal theme.
Optional: set GOOGLE_GENAI_API_KEY to generate method diagram via Gemini.
Run: python3 demo_academic.py
Output: output/Demo_Academic.pptx
"""
import sys, os
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_here, "..", "kit"))
from slide_kit import build_deck

# Optional Gemini image for the method_diagram slide.
# If no API key, the slide falls back to text-based steps.
method_img = None
if os.environ.get("GOOGLE_GENAI_API_KEY"):
    from gemini_image import generate as gen_image
    method_img = gen_image(
        "Clean technical architecture diagram for an academic paper. "
        "Central 'Agent' node in navy blue, with three tool modules "
        "arranged around it: 'Search Tool' top-left, 'Classifier' top-right, "
        "'Generator' bottom. Arrows flow from agent to tools and back. "
        "Below, a 'Memory Store' cylinder feeds back up. "
        "Flat vector, navy blue #1F4E79, minimalist, white background, 16:9.",
        model="gemini-3.1-flash-image-preview",
    )


SLIDES = [
    ("cover", {
        "kicker": "CONFERENCE TALK · 2026",
        "h1_line1": "Tool-Using Agents that",
        "h1_line2_accent": "Learn from Trajectories.",
        "lede": "A study in self-evolution for LLM agents — results on 500 tasks",
        "chips": [("PEER-REVIEWED",  "FFFFFF", "text"),
                  ("OPEN DATA",      "accent", "bg"),
                  ("CODE RELEASED",  "positive", "bg")],
    }),
    ("quote", {
        "quote": "The bottleneck in agent capability is no longer the model — it's how the agent learns from its own experience.",
        "attribution": "— Opening remark, Session 3",
    }),
    ("section_header", {
        "num": "01", "title": "Motivation",
        "subtitle": "Why static prompting isn't enough.",
    }),
    ("problem", {
        "watermark": "1",
        "kicker": "MOTIVATION",
        "title_line1_segs": [("Agents plateau ", "text"),
                             ("after deployment.", "accent")],
        "title_line2": "",
        "lede": "Large language models excel on the benchmark they were trained on, but their task-success rate stalls when deployed. No tool exists to let them learn from their own mistakes.",
        "cards": [
            ("52%", "task-success rate of GPT-4 on 500 agent tasks (baseline)"),
            ("0",   "tools in production today do online self-evolution"),
            ("14pp", "our reported improvement in 3 rounds · p<0.05"),
        ],
    }),
    ("method_diagram", {
        "kicker": "02 · METHOD",
        "title": "System architecture.",
        "image_path": method_img,  # None → falls back to text steps below
        "steps": ["Brief arrives",
                  "Agent plans + calls tool",
                  "Observe + reflect",
                  "Store trajectory",
                  "Fine-tune"],
        "caption": "Figure 1. Agent observes brief, selects tool, executes, observes. Successful trajectories feed back to fine-tune the base LLM (self-evolution loop).",
    }),
    ("bar_chart", {
        "kicker": "03 · RESULTS",
        "title": "Self-evolution closes the gap in 3 rounds.",
        "subtitle": "Task success (%) · 500 held-out briefs · higher = better",
        "categories": ["Round 0\n(baseline)", "Round 1", "Round 2", "Round 3"],
        "values": (52, 61, 68, 74),
        "series_name": "Success (%)",
        "source": "Evaluated on a held-out subset; base model: Qwen-14B-Instruct.",
    }),
    ("results_table", {
        "kicker": "04 · ABLATION",
        "title": "Which component matters?",
        "headers": ["Configuration", "Success %", "Tool Acc.", "Avg Steps"],
        "rows": [
            ["Static prompt (baseline)",    "52.0", "0.61", "14.2"],
            ["+ Trajectory memory",         "58.3", "0.69", "11.8"],
            ["+ Self-evolution",            "68.1", "0.76",  "9.4"],
            ["+ Exploration (ours)",        "74.2", "0.81",  "8.1"],
        ],
        "highlight_col": 1,
        "takeaway": "Exploration adds +6.1 pp on top of self-evolution.",
    }),
    ("moat_columns", {
        "kicker": "05 · FINDINGS",
        "title": "Three non-obvious takeaways.",
        "cards": [
            ("01", "Tools before model",
             "A 14B model with good tools beats a 70B model with weak tools. Tool design is the wedge."),
            ("02", "Failures teach",
             "63% of the improvement came from learning what NOT to do. Negative trajectories matter."),
            ("03", "Transfer holds",
             "Trained on 10 tasks, generalizes to 40+ held-out tasks at 91% of full performance."),
        ],
    }),
    ("references", {
        "kicker": "REFERENCES",
        "title": "Prior art.",
        "refs": [
            "Yao et al. (2022). ReAct: Synergizing Reasoning and Acting in LLMs. ICLR.",
            "Shinn et al. (2023). Reflexion: Language Agents with Verbal RL. NeurIPS.",
            "Schick et al. (2023). Toolformer: LMs Can Teach Themselves to Use Tools. NeurIPS.",
            "Zhou et al. (2024). Self-Evolving LLMs via Trajectory Collection. ACL.",
        ],
    }),
    ("closing", {
        "eyebrow": "QUESTIONS?",
        "headline": "Self-evolution is the next paradigm.",
        "sub": "Trajectories > prompts. Tools > model size.",
        "contact": "github.com/PHY041/claude-skill-slide-kit  ·  demo repo",
        "attribution": "Built with slide_kit · MIT license",
    }),
]


if __name__ == "__main__":
    out_dir = os.path.join(_here, "..", "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "Demo_Academic.pptx")
    build_deck(SLIDES, theme_key="academic_minimal", output_path=out,
               variant="rule", author="slide_kit demo")
    print(f"✓ {out}")
