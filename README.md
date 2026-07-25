# Professional Screenwriting AI Evaluation & Correction Dataset

A rights-cleared evaluation and correction dataset for creative-writing AI: **175 practitioner-reviewed contribution cards and 155 graduated rubric dimensions** capturing how a 20-year screenwriting practitioner evaluated and corrected AI-assisted screenplay development work — packaged for teams building, fine-tuning, or benchmarking AI systems that analyze, critique, or generate screenplays. It contains judgment data, not screenplays: no third-party script text appears anywhere in the corpus.

## Statistics

| Metric | Value |
|---|---|
| Packages | 28 |
| Files | 532 |
| Contribution cards | 175 (46 craft / 129 process) |
| Graduated rubric dimensions | 155 |
| Retrieval-index dimensions | 15 (10 craft + 5 process) |
| Failure types | 10 |
| Severity levels | 4 |
| Lifecycle stages | 5 |
| Coverage period | Feb 2023 – Sep 2025 |
| Validation | GEPA V4.1 — 70%→100% accuracy across two live screenplay tests; 0 overrides on the 18-score package benchmark |

## Provenance: the documented judgment story

The dataset's evaluation system was validated with GEPA (Genetic-Pareto Evaluation Prompt Architecture): five evaluator variants tested, and the selected **Dual-Lens + Comparative Anchoring** prompt then corrected by the practitioner — **70% accuracy on the first original-screenplay live test, three documented corrections, 100% on the second test**, plus an 18-score package benchmark with **zero overrides**. Every quality judgment passed the Two-Layer Judgment Architecture: AI as calibrated judge, 20-year practitioner as final authority.

Single practitioner, 100% owned, zero scraped content, audited chain of custody, de-identified with a verified redaction pass. Full provenance story: **https://screenwriting-tranche.pages.dev**

Full methodology, composition, and de-identification detail: see **[DATASHEET.md](DATASHEET.md)**.

## Access

- **Free gated sample** (15 cards + complete graduated rubric + eval schema): [Hugging Face — screenwriting-ai-evaluation-corrections-sample](https://huggingface.co/datasets/MyfilmsAI/screenwriting-ai-evaluation-corrections-sample)
- **Full edition**: AWS Data Exchange — coming soon. Licensed from $299/month.
- Also from Meta-Flywheel Ventures: the [California Civil Litigation Legal-AI Evaluation & Correction Dataset](https://github.com/myfilms79/california-civil-litigation-legal-ai-corrections) — a second rights-cleared judgment dataset from the same documented pipeline.

## Quick start

```bash
pip install huggingface_hub pandas
python tools/load_sample.py            # loads the gated sample (or the synthetic example)
python tools/score_with_rubric.py tools/demo_coverage.txt   # prints a scoring worksheet
```

`load_sample.py` pulls the 15-card sample from Hugging Face after you complete the 30-second access form; without access it falls back to the bundled synthetic example so every script in this repo runs out of the box.

## Licensing

- **Code in this repository** (everything under `tools/`): [MIT](LICENSE).
- **The dataset itself** (sample and full edition) is proprietary and licensed separately — see the [sample license](https://huggingface.co/datasets/MyfilmsAI/screenwriting-ai-evaluation-corrections-sample/blob/main/LICENSE-SAMPLE.md) on Hugging Face. The one card in `tools/synthetic_example.jsonl` is fabricated (marked SYNTHETIC) and carries no data license.

## Disclaimer

This dataset is not professional writing or business advice, does not guarantee market outcomes, and may not be used to identify any person, company, or project referenced in the data. Outputs of systems evaluated or trained with it require human review.
