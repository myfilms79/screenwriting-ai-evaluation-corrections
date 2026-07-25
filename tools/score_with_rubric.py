#!/usr/bin/env python3
"""Demo scorer: walk an AI-produced screenplay analysis (or coverage) through
the dataset's craft-dimension rubric structure and print a scoring worksheet.

This demo ships only the rubric STRUCTURE (dimension names and the level
scale). The full graduated rubrics -- per-level criteria and examples -- are
in the gated sample and full edition.

Usage:  python tools/score_with_rubric.py <analysis.txt>
"""
import sys
from pathlib import Path

# The 12 craft dimensions from the classification vocabulary.
DIMENSIONS = [
    "dialogue_subtext",
    "structural_logic",
    "character_voice",
    "pacing_rhythm",
    "tonal_register",
    "visual_storytelling",
    "thematic_coherence",
    "scene_construction",
    "exposition_management",
    "emotional_architecture",
    "narrative_economy",
    "genre_convention",
]

# The 5-level scale used across the graduated evaluation harnesses.
LEVELS = {
    1: "Critical Failure",
    2: "Below Standard",
    3: "Functional",
    4: "Strong",
    5: "Practitioner Standard",
}


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: python tools/score_with_rubric.py <analysis.txt>")
    path = Path(sys.argv[1])
    answer = path.read_text().strip()
    words = len(answer.split())

    print("=" * 70)
    print("SCREENWRITING-AI SCORING WORKSHEET")
    print(f"analysis file : {path.name}  ({words} words)")
    print("scale         : " + " | ".join(f"{n}={v}" for n, v in LEVELS.items()))
    print("=" * 70)
    print(f"\n--- analysis under evaluation (first 400 chars) ---\n"
          f"{answer[:400]}\n" + "-" * 52)

    print(f"\n{'craft dimension':<26} {'score (1-5)':<12} notes")
    print("-" * 70)
    for dim in DIMENSIONS:
        print(f"{dim:<26} {'[    ]':<12} ________________________")
    print("-" * 70)
    print(f"{'mean':<26} [    ]")

    print("""
How to use this worksheet:
  1. Score each dimension 1-5 against the graduated rubric criteria.
  2. The full rubrics (per-level criteria + examples) are in the free
     gated sample:
     https://huggingface.co/datasets/MyfilmsAI/screenwriting-ai-evaluation-corrections-sample
  3. For automated scoring, load sample_eval_schema.json from the sample
     and map each dimension's criteria into your evaluator prompt.
""")


if __name__ == "__main__":
    main()
