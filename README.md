# Academic Writing & Scientific Figure Skills

> A modular, cross-harness Agent Skill hub (**Antigravity / Claude Code / Codex**) empirically grounded in an audit of **642 top-tier papers** (`212` CNS & flagship journals + `430` top ML/CV/NLP/HCI/Agent conferences & frontier tech reports, plus `60` page-by-page visually audited ICML/OT/SSL/Bio-ML papers), packaging **68 modular vector SVG primitives**, **141 curated high-DPI reference crops**, and reusable Matplotlib figure kits.
>
> 面向顶刊与顶会科研论文写作、*Nature* / *Cell* / *Science* 及顶会多风格插图绘制、跨赛道改写与投稿工作量标准的跨框架 Agent Skill 仓库（原生兼容 Antigravity、Claude Code 与 Codex），按独立 `skills/<name>/SKILL.md` 模块组织。

---

## Empirical Corpus & Visual Asset Highlights

- **642 Curated High-Tier Papers Audited** (`212` Top Journals `T1–T5` + `430` Top Conferences & Frontier Tech Reports across 12 subbuckets, plus `60` dedicated ICML/OT/SSL/Bio-ML visual-craft PDFs).
- **68 Editable Modular Vector SVG Primitives** (`12` Top-Journal editorial & spatial-bio SVGs in `nature-scientific-figures` + `56` Top-Conference SVGs across 6 families in `top-conference-writing-figures`; zero drop shadows, zero CSS `<style>`, PyMuPDF + XML verified).
- **141 High-DPI (220 DPI) Tight-Cropped Reference Figures** (`68` Top-Journal plates incl. `10` *Cell* / *Cancer Cell* Graphical Abstracts stripped of publisher mastheads & *Science* watermarks + `73` Top-Conference exemplars across 9 categories incl. Agent Loops & Frontier Tech Reports).
- **9 Named Conference Figure Styles + 6 Venue-Calibrated Top-Journal Profiles** (`Nature`, `Cell`, `Science`, `Nature Methods`, `Nature Communications`, `Genome Biology`).

---

## Included Skills (`skills/`)

| Skill | Trigger & Scope | Key Assets |
| :--- | :--- | :--- |
| **[`nature-paper-writing`](./skills/nature-paper-writing/SKILL.md)** | Top-tier journal manuscript architecture (*Nature*, *Cell*, *Science*, *Nature Methods*, *Nature Biotechnology*, *Nature Medicine*, *Nature Communications*, *Genome Biology*), `N = 212` empirical benchmarks, cross-track journal↔conference translation, anti-landmine red-team auditing, LaTeX typesetting & JSON-to-LaTeX verification. | `SKILL.md`, **5 deep reference guides** (incl. `N = 212` benchmarks & `N = 642` cross-track playbook), clean NC/GB Main & SI `.tex` templates, `audit_manuscript_consistency.py` |
| **[`nature-scientific-figures`](./skills/nature-scientific-figures/SKILL.md)** | Publication-grade 300 DPI CNS print-edition (`7.2 in / 183 mm`) multi-panel journal figures: pure monochrome black-and-white skeleton + unified multi-color data (`METHOD_PALETTE`), flat vector geometry & ~45–60% real visual anchors per plate, zero PPT cards/text boxes/version tags, optional flat 2D sprites, and two-pass high-res visual QA. | `SKILL.md`, **5 visual/code reference guides** (incl. `cns_figure_playbook.md`), upgraded `figure_kit.py` (`apply_cns_rcparams`, `METHOD_PALETTE`, `add_true_circle`, `draw_raincloud_h/v`, `draw_split_violin`, `draw_zoom_lines`), **12 journal SVG primitives**, **68 masthead-free reference crops** (incl. 10 *Cell* GAs) |
| **[`top-journal-workload-bar`](./skills/top-journal-workload-bar/SKILL.md)** | Empirically calibrated (`N = 212`) journal-tier workload standards (`T1` CNS vs. `T2` *Nat. Methods/Biotech/Med* vs. `T3` *NC/GB* vs. preprints & conferences), confound-corrected 6-tier evidence ladder, archetype bars, fair-control matrices, and Route 1 / Route 2 / CNS-Main stop-loss gates. | `SKILL.md`, **5 workload & strategy guides** (incl. `N = 212` empirical tier calibration & `N = 642` cross-track pivot guide) |
| **[`top-conference-writing-figures`](./skills/top-conference-writing-figures/SKILL.md)** | Top-tier AI/ML, CV, NLP, Agentic AI, Robotics/HCI, Medical Imaging & Frontier Tech Report writing, style-locked figure design & 2025–2026 compliance (**NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, MICCAI, AAAI, KDD, ACL/EMNLP/COLM, UIST/CHI/RSS/VLDB**), distilled from `N = 430` + `N = 60` audited papers. | `SKILL.md`, **7 empirical reference guides**, **9 named visual styles** (incl. Style 7 zero-text-box Geometric, Style 8 Agent-Loop & Style 9 Frontier TechReport), upgraded `conference_figure_kit.py`, **56 editable SVG primitives**, v3.0 palettes JSON & **73 tight-cropped reference figures** |

---

## Quick Installation (AGY / Claude Code / Codex)

Clone the repository and run the installer for your OS. By default it installs all skills under `skills/` into the shared `.agents/skills/` directory (and optionally mirrors to `~/.claude/skills/` and `~/.codex/skills/`):

### Windows (PowerShell)
```powershell
git clone https://github.com/zfginucas/academic-writing-figure-skills.git
cd academic-writing-figure-skills
.\scripts\install_skills.ps1
# Install to all three harnesses (AGY + Claude Code + Codex):
.\scripts\install_skills.ps1 -AllHarnesses
```

### macOS / Linux (Bash)
```bash
git clone https://github.com/zfginucas/academic-writing-figure-skills.git
cd academic-writing-figure-skills
bash scripts/install_skills.sh
# Install to all three harnesses (AGY + Claude Code + Codex):
bash scripts/install_skills.sh --all
```

---

## Repository Architecture & Adding Future Skills

Every skill is completely self-contained so new skills can be added without modifying existing ones:

```text
academic-writing-figure-skills/
├── README.md
├── LICENSE
├── scripts/
│   ├── install_skills.ps1          # Windows installer
│   └── install_skills.sh           # macOS / Linux installer
└── skills/
    ├── nature-paper-writing/
    │   ├── SKILL.md                # Entrypoint (YAML frontmatter + workflow)
    │   ├── references/             # Narrative, anti-landmine, LaTeX, N=212 benchmarks & N=642 cross-track guide
    │   ├── templates/              # Zero-overfull Main & SI LaTeX templates
    │   └── scripts/                # Automated JSON-to-LaTeX & log auditor
    ├── nature-scientific-figures/
    │   ├── SKILL.md                # Entrypoint (venue-calibrated aesthetics + hybrid vector/sprite workflow)
    │   ├── references/             # Palette, hybrid matting, Matplotlib patterns & N=212 journal anatomy
    │   ├── scripts/                # Reusable figure_kit.py helper module (VENUE_PROFILES + zoom cones + brackets)
    │   └── assets/                 # 12 journal SVG primitives & 68 masthead-free crops (incl. 10 Cell GAs)
    ├── top-journal-workload-bar/
    │   ├── SKILL.md                # Entrypoint (tier calibration + evidence gating)
    │   └── references/             # Tier matrix, evidence ladder, stop-loss, N=212 calibration & cross-track guide
    └── top-conference-writing-figures/
        ├── SKILL.md                # Entrypoint (9 visual styles + 12-subbucket workflow)
        ├── references/             # Styles 1-9, writing blueprint, submission rules, N=430 + N=60 audits & cross-track
        ├── scripts/                # conference_figure_kit.py (1:1 venue widths, Styles 1-9 helpers & SVG catalog)
        └── assets/                 # v3.0 palettes JSON, 56 modular SVG primitives & 73 tight-cropped reference figures
```

### Convention for Adding New Skills
1. Create `skills/<kebab-case-skill-name>/SKILL.md` with standard YAML frontmatter (`name` and trigger-rich `description`).
2. Keep `SKILL.md` crisp and actionable (~80–160 lines); place deep checklists, rubrics, and empirical tables in `references/`, reusable templates in `templates/`, curated visual libraries in `assets/`, and deterministic validators/helpers in `scripts/`.
3. Add one row to the **Included Skills** table above and re-run the installer.

---

## Core Philosophy (Distilled Lessons)

1. **Positive-Pillar Storytelling, Venue-Locked Discipline**: Lead titles, abstracts, and Results headings with the genuine scientific problem solved—never defensive patchwork—while obeying strict venue boundaries (e.g., `0.0%` Page-1 teasers and `0` main tables median in published journals vs. `38.2%` Page-1 teasers, `3–7` `booktabs` tables, late Related Work, and surgical ablations in modern top conferences).
2. **Editorial Vector Precision + Zero PPT Text-Box Walls**: Pair clean flood-fill-matted illustrations and modular vector SVG primitives (`68` total) with Matplotlib vector typography, spatial maps with physical scale bars, Sankey/alluvial flows, zero-text-box geometric primitives (Style 7), closed-loop agent schematics (Style 8), and spotlight-vs-gray frontier scaling strips (Style 9).
3. **Reviewer-Proof Evidence Before Polish**: Verify anti-circularity, orthogonal modality proof, equal-granularity / equal-model / fair-hardware controls, forensic leakage checks, and exact JSON-to-LaTeX numeric parity *before* claiming a target tier. Every number in prose, tables, and figures must be programmatically auditable against raw result JSONs.

---

## Planned Future Skills (Roadmap)

- `peer-review-rebuttal`: Structured point-by-point response letters and reviewer triage matrices.
- `graphical-abstract-toc`: Dedicated single-panel TOC / Graphical Abstract composition rules expanding our 10 *Cell* Press GA templates.
- `tikz-architecture-diagrams`: Publication-grade vector method diagrams in TikZ/PGFPlots and SVG-to-PDF pipelines.
- `grant-proposal-nsfc`: Structured scientific hypothesis and experimental roadmap drafting for research grants.

## License

MIT License. See [LICENSE](./LICENSE).
