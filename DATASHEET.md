# Datasheet: Professional Screenwriting AI Evaluation & Correction Dataset

*Following the structure of Gebru et al., "Datasheets for Datasets" (2021).*

**Dataset:** Professional Screenwriting AI Evaluation & Correction Dataset (Clean Commercial Edition v1)
**Provider:** Meta-Flywheel Ventures
**Edition build date:** 2026-07-25
**Companion page:** https://screenwriting-tranche.pages.dev
**Free gated sample:** https://huggingface.co/datasets/MyfilmsAI/screenwriting-ai-evaluation-corrections-sample

---

## 1. Motivation

**Why was the dataset created?**
Creative-writing AI is evaluated almost entirely by generic quality heuristics — no public dataset documents how a working professional actually judges AI-assisted screenplay development: what the AI got wrong, why it was wrong, and what professional-grade looks like at each level. This dataset captures that judgment signal: practitioner-reviewed evaluation patterns, corrections, and graduated rubrics produced during real development work, not in a lab setting.

**Who created it, and on whose behalf?**
A practitioner with 20 years of professional screenwriting experience, working on their own original projects with AI assistance. The dataset is packaged and commercialized by Meta-Flywheel Ventures (MFV).

**What is the underlying material?**
The practitioner's own AI-assisted screenplay development conversations (February 2023 – September 2025): script analysis, coverage, pilot development, treatment revision, and evaluation-system design for the practitioner's original projects. No third-party screenplay text is reproduced; published works appear only as titles in analysis and critique context.

## 2. Composition

**What does the dataset comprise?**

| Component | Count |
|---|---|
| Packages | 28 |
| Files | 532 |
| Contribution cards | 175 (46 craft / 129 process) |
| Graduated rubric dimensions (with per-level criteria) | 155 |
| Retrieval-index dimensions | 15 (10 craft + 5 process) |

**What is a package?**
One practitioner-confirmed development conversation, expanded into a fixed 19-file structure: provenance header, visibility check, message index, thread snapshot, contribution cards, standing brief, binary + graduated evaluation harnesses, open questions/contradictions, organizer output, machine-ready appendices, retrieval JSON, eval-schema JSON, retrieval index (CSV + JSON), and support documentation.

**Classification vocabulary:**

- **Craft dimensions (12 defined in the vocabulary; 10 represented in the retrieval index):** dialogue_subtext, structural_logic, character_voice, pacing_rhythm, tonal_register, visual_storytelling, thematic_coherence, scene_construction, exposition_management, emotional_architecture, narrative_economy, genre_convention
- **Process dimensions (5):** evaluation_methodology, workflow_governance, prompt_architecture, publication_normalization, evidence_discipline
- **Failure types (10):** exposition_dump, voice_drift, logic_break, tonal_inconsistency, format_violation, redundancy_verbosity, missing_context, over_generalization, instruction_misinterpretation, quality_threshold_failure
- **Severity levels (4):** cosmetic, functional, structural, fundamental
- **Lifecycle stages (5):** outlining, first_draft, scene_revision, dialogue_polish, final_pass

**A methodological note on card types.** During renovation, practitioner spot-checking revealed that roughly 40% of contribution cards document process and methodology patterns rather than screenplay craft. Instead of forcing them into craft categories, the classification vocabulary was expanded with the 5 process dimensions and a `card_type` field, and the entire corpus was re-tagged — accurate classification over expedient approximation. The final split is 46 craft / 129 process.

**Does the dataset contain confidential or personal data?**
No. Private individuals and companies are replaced with typed tokens; filesystem identities are tokenized; the practitioner byline is tokenized as `[PRACTITIONER]`; raw API response files are excluded to the provider diligence vault. One package containing cross-domain content from an unrelated legal matter was excluded entirely. See §4.

## 3. Collection Process

**How was the raw data acquired?**
From the practitioner's own AI conversation exports. Original exports and the source corpus are held read-only; all processing wrote to separate build trees.

**How was the corpus built?**
Under the Two-Layer Judgment Architecture and a three-tier execution model:

| Layer / Tier | Role |
|---|---|
| Layer 1 — AI as calibrated judge | A frontier model, instructed by the GEPA-optimized evaluation prompt, produces dimensional scores and evidence-linked analysis |
| Layer 2 — practitioner as final authority | Approves, denies, or annotates every judgment; deny/annotate outputs are preference-grade signal |
| Tier 1 — deterministic tooling | File management, verification gates, audit logs |
| Tier 2 — frontier AI (interpretive) | Rubric expansion and retrieval classification; provisional until approved |
| Tier 3 — practitioner | Final authority at every milestone gate |

Each package was produced through a multi-stage, audited AI-assisted renovation process with practitioner review at every gate. Identity discipline: package_id → conversation_id → source thread, verified character-by-character; zero identity-chain failures and zero cross-contamination across the corpus. Append-only process logs (state, decisions, friction, rules) were maintained throughout and are retained for audit.

**Quality validation (GEPA).**
The evaluation system was validated with GEPA (Genetic-Pareto Evaluation Prompt Architecture): five evaluator variants tested; the selected Dual-Lens + Comparative Anchoring prompt was live-tested against the practitioner's original screenplays. First live test: 70% accuracy (three practitioner overrides, each with documented rationale). The three corrections — on narrative economy, tonal register, and dialogue subtext — were built into the prompt (V4.1). Second live test: **100% accuracy, zero overrides, all three corrected dimensions scoring correctly.** A separate package-evaluation benchmark scored 18 dimensions across 3 packages with **0 practitioner overrides**. The corrected prompt and both test records ship with the dataset.

## 4. Preprocessing: De-identification

**Method.** Scripted, ordered pattern replacement over all text assets, followed by residual scans on the finished build. Source corpus read-only throughout.

| Category | Treatment |
|---|---|
| Filesystem identity paths (~1,198) | `/Users/[USER]` |
| Private literary manager (~7) | `[LIT-MANAGER-1]` |
| Management company (~3) | `[MGMT-COMPANY-1]` |
| Third-party individual (~2) | `[THIRD-PARTY-1]` |
| Practitioner byline (~3) | `[PRACTITIONER]` |
| One package of cross-domain content (unrelated legal matter) | Excluded entirely (21 files, provider vault) |
| Raw API response files (56) + GEPA raw benchmark JSONs (6) | Excluded (provider vault) |

**What was intentionally preserved:** public figures cited as craft references, published works discussed critically by title, the practitioner's own project titles, and fictional character names.

**Verification:** residual scans for every removed identifier and all cross-domain flag strings: 0 findings; all 112 JSON files parse cleanly; all 28 packages uniform at 19 files; the three benchmark packages verified present and unaffected by exclusions. Pre-publication human review over free-text narrative remains a provider-checklist gate.

## 5. Uses

**Intended uses.**

1. **Evaluating script-analysis AI:** 155 graduated rubric dimensions with per-level criteria as a practitioner-calibrated scoring standard.
2. **Quality control and red-teaming:** targeted test suites by failure type, severity, and lifecycle stage.
3. **Reward-model / LLM-judge calibration:** the corrected evaluator and its documented 70%→100% improvement as both calibration target and alignment case study.
4. **Retrieval and RAG:** every card ships as a standalone retrieval-ready JSON unit with full taxonomy tags and a queryable index.
5. **Preference-learning research:** approve/deny/annotate judgment records where separately licensed.

**Out-of-scope uses.** Not professional writing or business advice; no guarantee of market outcomes; no re-identification of any person, company, or project; not a source of third-party screenplay text (it contains none).

## 6. Distribution

| Channel | What | Terms |
|---|---|---|
| Hugging Face (gated) | 15-card sample + complete graduated rubric + eval schema + field dictionary | Free; evaluation use; no redistribution; no re-identification |
| AWS Data Exchange | Full edition | Commercial license, from $299/month; listing in progress |
| This repository | Code, documentation, one synthetic example card | MIT (code only — no real data in this repo) |

The dataset itself is proprietary. Full-edition rights (including any model-training rights) are licensed separately.

## 7. Maintenance

**Maintainer:** Meta-Flywheel Ventures.
**Contact:** myfilms79@gmail.com
**Versioning:** the corpus is a completed collection; maintenance is limited to packaging corrections, de-identification improvements, and documentation. Edition builds are dated; this datasheet describes the Clean Commercial Edition of 2026-07-25.
**Erratum policy:** residual-identifier reports are corrected in a new edition build and documented in the rights & redaction report.
