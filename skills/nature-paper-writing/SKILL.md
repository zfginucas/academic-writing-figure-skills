---
name: nature-paper-writing
description: >-
  Drafts, refactors, red-team audits, and compiles top-tier academic manuscripts and Supplementary
  Information (Nature, Cell, Science, Nature Methods, Nature Biotechnology, Nature Medicine, Nature
  Communications, Genome Biology). Grounded in an empirical audit of N = 212 top-tier journal papers
  and N = 642 cross-track journal-vs-conference comparisons. Works across Antigravity (AGY), Claude
  Code, and Codex. Use whenever writing a scientific paper, rewriting a Results narrative, calibrating
  venue-specific titles/abstracts/limitations, translating conference drafts to journals, removing
  reviewer landmines, unifying terminology, building LaTeX/SI PDFs, or verifying numeric parity
  against raw experimental JSONs (论文写作、顶刊精修、拆雷定稿、LaTeX排版、会议转期刊).
---

# Top-Tier Scientific Paper Writing & Anti-Landmine Auditing (`nature-paper-writing`)

Turn raw experimental logs, JSON benchmarks, and method code into a cohesive, reviewer-proof manuscript + Supplementary Information PDF meeting *Nature Communications* / *Genome Biology* / *Nature Methods* publication standards.

---

## 1. Non-Negotiable Principles

1. **Positive-Pillar Scientific Narrative (Never Defensive Framing)**:
   - Frame the Title, Abstract, Introduction, and every Results subheading around the **broad scientific problem solved** (e.g., *cross-scale tissue heterogeneity*, *zero-ground-truth self-verification*, *full-resolution scalability*), NEVER a narrow defensive symptom (e.g., *"how we fight over-smoothing"*).
   - Organize Results around **3–5 proactive, logically ascending pillars**, each anchored by a main Figure and a crisp claim-driven subheading.
2. **Honest Rigor Without Self-Sabotage**:
   - Every quantitative claim in prose, tables, and captions MUST match raw JSON outputs to the reported decimal place.
   - Secondary trade-offs, cross-model historical references, and edge-case caveats MUST be disclosed objectively — placed cleanly inside **table footnotes, dedicated Ablation subsections, or Discussion/Limitations** so they build reviewer trust without interrupting main-text highlights.
3. **100% Unified, Code-Free Scientific Naming**:
   - Purge internal project jargon, version numbers (`v5.6`, `exp_run3`), split codes (`Dev-16`, `A3`), and informal labels (`Bare`, `VO`, `d_LSO`) before finalization.
   - Define every method name cleanly on first use (e.g., `General-Purpose Agent` instead of `Bare`, `Non-spatial PCA (lineage control)` instead of raw `PCA_GMM`) and verify **0 legacy-term hits** via automated regex check.
4. **Zero-Error, Zero-Overflow Visual Proof**:
   - Never declare a manuscript done after `pdflatex` returns exit code 0 alone. Always audit `.log` for `0` errors, `0` undefined refs/citations, and `0` Overfull `\hbox` (>10 pt), run automated JSON-to-LaTeX parity verification, and **visually inspect every rendered PDF page** as images.

---

## 2. End-to-End Writing & Refactoring Workflow

1. **Data Freeze & Ground-Truth Extraction**:
   - Freeze all experimental JSONs before editing prose. Never quote numbers from memory or chat summaries; dump exact numbers directly from raw JSONs via Python.
   - Run the red-team audit in [references/anti_landmine_checklist.md](./references/anti_landmine_checklist.md) to identify and neutralize any inflated superlatives, metric circularity, unequal controls, or missing caveats.
2. **Narrative Architecture & Outline**:
   - Calibrate target venue budgets, title colon rules, abstract move counts, and Limitations placement against [references/journal_empirical_benchmarks.md](./references/journal_empirical_benchmarks.md) (`N = 212` empirical audit across *Nature*, *Cell*, *Science*, *Nature Methods*, *Nature Communications*, and *Genome Biology*):
     - **Title Colon Gradient**: Strip `Acronym:` colons before submitting to *Nature* (`0/28` research articles), *Science* (`0/8`), *Nature Biotechnology* (`0/10`), or *Nature Medicine* (`1/8`); keep `Acronym: subtitle` for *Genome Biology* (`81.8%`) and *Nature Methods* toolboxes (`42.4%`).
     - **Venue Budgets & Page-1 Law**: Never place a Page-1 teaser figure in a published journal draft (`0.0%` across `T1–T3` journals); keep main tables to `0–1` (`70.8%` of journals have `0` main tables); compress *Cell* Summaries to `~150` words (`152.0` median) with a dedicated `Limitations of the study` section (`80.0%` dedicated), whereas *Nature*/*Nat. Methods*/*NC*/*GB* fold limitations into the final 1–2 paragraphs of Discussion (`56.8%–63.6%`).
     - **Cross-Track Pivots**: When upgrading a NeurIPS/ICLR/CVPR/MICCAI paper to a top journal (or compressing a journal draft for a conference), follow the 5-gate translation checklists in [references/journal_vs_conference_translation.md](./references/journal_vs_conference_translation.md) (`N = 212` vs. `N = 430`).
   - Map all evidence onto a 4-pillar arc following [references/narrative_and_storytelling.md](./references/narrative_and_storytelling.md):
     - **Pillar 1 (Paradigm & Problem)**: Why static baselines / unanchored agents fail, and the core algorithmic mechanism.
     - **Pillar 2 (Controlled Head-to-Head & Orthogonal Proof)**: Controlled same-model / cross-harness / peer-agent gains + independent non-circular physical modality validation.
     - **Pillar 3 (Scale Ceiling & Broad Generalization)**: Breaking full-resolution compute/memory walls (vs. fair GPU controls) + donor-disjoint multi-platform generalization.
     - **Pillar 4 (Mechanistic Biology, Ablations & Clinical Translation)**: Concrete biological discovery, systematic component ablations proving every module earns its keep, and fair clinical translation.
3. **LaTeX Authoring (Main + SI)**:
   - Start from [templates/main_manuscript_nc.tex](./templates/main_manuscript_nc.tex) and [templates/supplementary_info_nc.tex](./templates/supplementary_info_nc.tex).
   - Apply every typesetting rule in [references/latex_publication_guide.md](./references/latex_publication_guide.md) (especially `\resizebox{\textwidth}{!}` / `tabularx` for wide tables, mandatory blank line before table footnotes, and `{Acronym}` bracing in `references.bib`).
4. **4-Pass Compile + Automated Consistency Audit**:
   - Compile Main (`pdflatex -> bibtex -> pdflatex -> pdflatex`) and SI (`pdflatex -> pdflatex`).
   - Run [scripts/audit_manuscript_consistency.py](./scripts/audit_manuscript_consistency.py) with a JSON manifest verifying:
     - `0` forbidden/legacy terms and `0` removed-landmine phrases;
     - `100%` numeric match between raw JSON metrics and `.tex` prose/tables;
     - `0` LaTeX errors, `0` undefined references/citations, `0` severe Overfull `\hbox`.
5. **Mandatory Page-by-Page Visual Inspection**:
   - Inspect every page of both Main PDF and SI PDF via image rendering. Check for side-wrapped table footnotes, clipped margins, broken float spacing, awkward hyphenation, and lowercase acronyms in References. Fix all visual defects, recompile, and re-verify before delivery.

---

## 3. Pre-Submission Checklist

- [ ] Title, Abstract, and all Results subheadings lead with proactive scientific contributions (zero defensive framing).
- [ ] Every internal variable name and legacy baseline term (`Bare`, raw column keys, version tags) has been replaced globally.
- [ ] Every superlative (`#1 across all`, `doubles`, `always outperforms`) has been verified against raw JSONs and softened/qualified wherever an exception exists.
- [ ] Non-spatial controls, historical cross-model baselines, and shared-GPU VRAM conditions are explicitly labeled in tables and footnotes.
- [ ] Methods is complete and self-contained (~2,500–4,000 words for *Nature Communications* / *Genome Biology*) including statistical tests, multiple-testing corrections, hardware specs, and software versions.
- [ ] Title colon usage, Abstract word count (`~205w` Nature/NC; `~150w` Cell; `~230w` GB), Main Table count (`0–1`), and Limitations placement match the empirical venue playbook in [references/journal_empirical_benchmarks.md](./references/journal_empirical_benchmarks.md).
- [ ] `audit_manuscript_consistency.py` passes **100%** of checks (`failed = 0`).
- [ ] Both Main PDF and SI PDF have been visually inspected page-by-page with 0 layout defects.
