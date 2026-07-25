#!/usr/bin/env python3
"""Load the gated 15-card sample from Hugging Face, or fall back to the
bundled synthetic example if you don't have access yet.

Usage:  python tools/load_sample.py
Deps:   pip install huggingface_hub
"""
import json
from pathlib import Path

DATASET = "MyfilmsAI/screenwriting-ai-evaluation-corrections-sample"
DATASET_URL = f"https://huggingface.co/datasets/{DATASET}"
SYNTHETIC = Path(__file__).parent / "synthetic_example.jsonl"


def read_jsonl(path) -> list[dict]:
    records = []
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):  # '#' lines are comment headers
            records.append(json.loads(line))
    return records


def main() -> None:
    try:
        from huggingface_hub import hf_hub_download
        path = hf_hub_download(repo_id=DATASET, repo_type="dataset",
                               filename="sample_15_cards.jsonl")
        records = read_jsonl(path)
        source = "Hugging Face gated sample"
    except Exception:
        print(f"""
Could not download the gated sample (no access yet, or not logged in).

  -> Access is free and takes ~30 seconds: fill the short form at
     {DATASET_URL}
     then run `hf auth login` and re-run this script.

Falling back to the bundled SYNTHETIC example card.
""")
        records = read_jsonl(SYNTHETIC)
        source = "synthetic example (fabricated, for demo only)"

    print(f"Loaded {len(records)} card(s) from: {source}\n")
    r = records[0]
    for key in ("card_id", "card_type", "dimension", "failure_type",
                "severity", "applicable_stage"):
        print(f"  {key:18} {r.get(key, '—')}")
    print(f"\n  title: {r.get('title', '')}")
    print(f"  card_text (first 300 chars):\n    {r.get('card_text', '')[:300]}")


if __name__ == "__main__":
    main()
