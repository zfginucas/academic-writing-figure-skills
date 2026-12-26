# Academic Writing & Scientific Figure Skills

> A modular, cross-harness Agent Skill hub (**Antigravity / Claude Code / Codex**) distilling battle-tested craft for top-tier academic paper writing, *Nature* / DEVO-grade scientific figure production, and journal-tier experimental workload calibration.
>
> 面向顶刊科研论文写作、*Nature* / DEVO 级插图绘制与投稿工作量标准的跨框架 Agent Skill 仓库（原生兼容 Antigravity、Claude Code 与 Codex），按独立 `skills/<name>/SKILL.md` 模块组织，持续扩展更多科研写作与可视化 Skill。

---

## Included Skills (`skills/`)

| Skill | Trigger & Scope | Key Assets |
| :--- | :--- | :--- |
| **[`nature-paper-writing`](./skills/nature-paper-writing/SKILL.md)** | Top-tier manuscript architecture (*Nature Methods*, *Nature Communications*, *Genome Biology*), narrative refactoring, anti-landmine red-team auditing, LaTeX typesetting & JSON-to-LaTeX consistency verification. | `SKILL.md`, 3 deep reference guides, clean NC/GB Main & SI `.tex` templates, `audit_manuscript_consistency.py` |
| **[`nature-scientific-figures`](./skills/nature-scientific-figures/SKILL.md)** | Publication-grade 300 DPI multi-panel scientific figures combining AI-generated biomedical sprites (flood-fill alpha matted) with crisp Matplotlib vector composition, panel diversity rules, and mandatory visual QA. | `SKILL.md`, 3 visual/code reference guides, drop-in `figure_kit.py` helper library |
| **[`top-journal-workload-bar`](./skills/top-journal-workload-bar/SKILL.md)** | Objective journal-tier calibration (*Nature Methods* vs. *Nature Communications* / *Genome Biology* vs. *Bioinformatics* / *NeurIPS D&B*), 6-tier reviewer-proof evidence ladder, fair-control design, and Route 1 / Route 2 stop-loss planning. | `SKILL.md`, journal-tier workload matrix, experimental evidence ladder, staged execution & forensic audit playbook |
| **[`top-conference-writing-figures`](./skills/top-conference-writing-figures/SKILL.md)** | Top-tier AI/ML, CV, Medical Imaging & Data Mining conference writing, style-locked figure design & 2025–2026 submission compliance (**NeurIPS, ICML, ICLR, CVPR, ICCV, ECCV, MICCAI, AAAI, KDD**), distilled from 348 accepted/award-winning papers. | `SKILL.md`, 4 empirical reference guides, **6 named visual styles**, `conference_figure_kit.py`, 12 editable SVG diagram primitives, hex palettes JSON & 28 curated award-paper reference crops |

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
    │   ├── references/             # Narrative, anti-landmine, and LaTeX craft guides
    │   ├── templates/              # Zero-overfull Main & SI LaTeX templates
    │   └── scripts/                # Automated JSON-to-LaTeX & log auditor
    ├── nature-scientific-figures/
    │   ├── SKILL.md                # Entrypoint (aesthetics + hybrid vector/sprite workflow)
    │   ├── references/             # Palette, hybrid matting, Matplotlib patterns
    │   └── scripts/                # Reusable figure_kit.py helper module
    ├── top-journal-workload-bar/
    │   ├── SKILL.md                # Entrypoint (tier calibration + evidence gating)
    │   └── references/             # Workload matrix, evidence ladder, stop-loss guide
    └── top-conference-writing-figures/
        ├── SKILL.md                # Entrypoint (6 visual styles + 9-venue workflow)
        ├── references/             # Figure styles, writing blueprint, 2025-2026 submission rules, N=348 audit
        ├── scripts/                # conference_figure_kit.py (1:1 venue widths & plot/diagram helpers)
        └── assets/                 # Hex palettes JSON, 12 original SVG primitives & 28 award-paper crops
```

### Convention for Adding New Skills
1. Create `skills/<kebab-case-skill-name>/SKILL.md` with standard YAML frontmatter (`name` and trigger-rich `description`).
2. Keep `SKILL.md` crisp and actionable (~100–200 lines); place deep checklists, rubrics, and code recipes in `references/`, reusable templates in `templates/`, and deterministic validators/helpers in `scripts/`.
3. Add one row to the **Included Skills** table above and re-run the installer.

---

## Core Philosophy (Distilled Lessons)

1. **Positive-Pillar Storytelling, Never Defensive Patchwork**: Lead titles, abstracts, and Results headings with the genuine scientific problem solved (e.g., *scale mismatch across heterogeneous tissues*, *lack of zero-GT verification*), never narrow defensive framing. Place real boundaries and secondary trade-offs cleanly in footnotes, ablation sections, and Limitations — honest without self-sabotage.
2. **Editorial Vector Precision + Biological Richness (Zero PPT Boxes)**: Never draw figures as crude text boxes connected by arrows, and never stack monotonous bar/box plots. Pair clean flood-fill-matted anatomical/mechanism illustrations with Matplotlib vector typography, spatial maps with physical scale bars, Sankey/alluvial flows, slopegraphs, dot-plots, and risk–coverage frontiers.
3. **Reviewer-Proof Evidence Before Polish**: Verify anti-circularity, equal-granularity / equal-model / fair-hardware controls, forensic leakage checks, and exact JSON-to-LaTeX numeric parity *before* claiming a journal tier. Every number in prose, tables, and figures must be programmatically auditable against raw result JSONs.

---

## Planned Future Skills (Roadmap)

- `peer-review-rebuttal`: Structured point-by-point response letters and reviewer triage matrices.
- `graphical-abstract-toc`: Single-panel TOC / Graphical Abstract composition rules for *Nature* / *Cell* / *Science* families.
- `tikz-architecture-diagrams`: Publication-grade vector method diagrams in TikZ/PGFPlots and SVG-to-PDF pipelines.
- `grant-proposal-nsfc`: Structured scientific hypothesis and experimental roadmap drafting for research grants.

## License

MIT License. See [LICENSE](./LICENSE).
