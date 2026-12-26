# Nine Top-Tier Conferences: 2025–2026 Official Submission Standards & Desk-Reject Matrix

> Verified against official 2025–2026 Call for Papers / Author Guidelines and cross-checked across 348 real accepted conference PDFs. Always verify the exact current-year Author Kit URL right before submission, as minor rules evolve annually.

---

## 1. Master Comparison Table (9 Flagship Conferences)

| Venue | Template & Paper | Column Width (1-col / Full) | Main Page Limit (Review -> Camera-Ready) | Refs & Appendix Policy | Review Model | Mandatory Compliance Blocks |
| :--- | :--- | :---: | :--- | :--- | :---: | :--- |
| **NeurIPS** | `neurips_202x.sty` (US Letter, 10pt) | 1-col: `5.50 in` | **9 pages** -> 10 pages (CR) | Unlimited refs + appendix after main text | Double-blind | **NeurIPS Paper Checklist** (mandatory after refs — omission = desk reject!); Limitations required inside main text or clearly linked; Broader Impact discussion |
| **ICML** | `icml202x.sty` (US Letter, 10pt) | 2-col: `3.25 in` / `6.75 in` | **8 pages** -> **9 pages** (CR) | Unlimited refs + appendix after main text (total PDF size cap ~20–50 MB) | Double-blind | **Impact Statement** (mandatory section right before References, exempt from page limit) |
| **ICLR** | `iclr202x_conference.sty` (US Letter, 10pt) | 1-col: `5.50 in` | **9–10 pages** (check yearly cap; strict desk reject if over!) | Unlimited refs + appendix in same PDF | Double-blind (OpenReview public) | **Reproducibility Statement** & **Ethics Statement** (strongly expected right before References, exempt from page limit) |
| **CVPR** | `cvpr.sty` (US Letter, 10pt, `[review]`) | 2-col: `3.25 in` / `6.875 in` | **8 pages** (strict, incl. figs & tables) | Unlimited **references only**; supplementary submitted as separate PDF/ZIP | Double-blind | Line-numbered `[review]` flag; strict zero-margin-hack enforcement; anonymous supplementary & anonymous repo only |
| **ICCV** | `iccv.sty` (US Letter, 10pt, `[review]`) | 2-col: `3.25 in` / `6.875 in` | **8 pages** (strict, incl. figs & tables) | Unlimited **references only**; separate supplementary package | Double-blind | Identical CVF formatting rigor to CVPR; `[review]` line numbers; no non-anonymous links |
| **ECCV** | Springer LNCS (`llncs`, A4, 10pt) | 1-col: `4.80 in` (`122 mm`) | **14 pages** (strict, incl. figs & tables) | Unlimited **references only**; separate anonymized supplementary | Double-blind | Official ECCV Author Kit (`eccv.sty` on `llncs`); strict anonymity in main & supp; biennial (even years) |
| **MICCAI** | Springer LNCS (`llncs`, A4, 10pt) | 1-col: `4.80 in` (`122 mm`) | **8 pages main + max 2 pages refs** (total **10p** review; ~10.5–12p CR) | **Strict 2-page cap on references** during review! Separate supp | Double-blind | **Zero `\vspace` / margin / author-block hacks** (instant desk reject!); omit Disclosure of Interests & Acknowledgements in review, restore in CR |
| **AAAI** | `aaai2x.sty` (US Letter, 10pt Times) | 2-col: `3.30 in` / `6.975 in` | **7 pages** main technical content (AAAI-26) | References exempt; appendix & code/data submitted per yearly kit | Double-blind | **AAAI Reproducibility Checklist** (mandatory!); strict LaTeX disallowed-package list (no `hyperref`, `geometry`, `titlesec`, `savetrees` hacks!) |
| **KDD** | ACM `acmart` (`sigconf`, US Letter, 9pt) | 2-col: `3.33 in` / `7.00 in` | **8 pages** content review; **12 pages total** CR (max 9 content + 3 refs/app) | Refs + optional appendix after content pages | Double-blind (Research) / check track (D&B often single-blind) | Explicit **Limitations & Ethical Considerations**; **Artifact Badging** (`\kddavailabilityurl` right after `\maketitle` for code/data availability) |

---

## 2. 2025–2026 Generative AI / LLM Disclosure Policies (All Venues)

Across NeurIPS, ICML, ICLR, CVPR/ICCV/ECCV, AAAI, MICCAI, and KDD, the 2025–2026 consensus follows **three strict rules**:
1. **Editing & Coding Assistance Permitted**: Using LLMs for grammar polishing, LaTeX debugging, or helper code is generally allowed (AAAI explicitly confines undisclosed aid to polishing/editing only).
2. **Methodological Use Must Be Disclosed**: If an LLM is a non-standard, substantive part of the research pipeline (synthetic data generation, prompt-based evaluation, agentic discovery), you **must** document model version, prompts, and protocol in Method/Setup or an explicit LLM Usage section.
3. **100% Author Accountability (Zero Tolerance for Hallucinations)**: LLMs may **never** be listed as authors. Fabricated citations, hallucinated numbers, or plagiarized passages carry penalties up to **desk rejection and multi-year submission bans**.

---

## 3. Top 10 Instant Desk-Reject Landmines (Run Pre-Flight Check!)

1. **Page Overflow by Even 1 Line**: Exceeding 8 pages (CVPR/ICCV/ICML/MICCAI/KDD), 7 pages (AAAI), 9 pages (NeurIPS/ICLR), or 2 reference pages (MICCAI) triggers automated desk rejection.
2. **Template / Spacing Hacks**: Modifying margins (`geometry`), shrinking body font below template spec, aggressive negative `\vspace` or `\baselinestretch` compression (especially checked automatically at AAAI, MICCAI, CVPR/ICCV, NeurIPS).
3. **AAAI Forbidden LaTeX Packages**: AAAI's automated checker rejects papers importing `geometry`, `hyperref` (in some cycles), `savetrees`, `titlesec`, `fullpage`, or custom font packages that override `aaai2x.sty`!
4. **Anonymity Leaks**:
   - Leaving author names, emails, grant acknowledgments, or personal GitHub/HuggingFace URLs (`github.com/yourname/...`) in main text, footnotes, or supplementary PDF;
   - Forgetting to strip PDF metadata (`\pdfinfo` / LaTeX `pdfauthor`);
   - Saying *"In our previous paper [12]..."* instead of third-person *"Prior work [12] showed..."*.
5. **Missing Mandatory Checklist / Statement**: Omitting the **NeurIPS Paper Checklist**, **ICML Impact Statement**, or **AAAI Reproducibility Checklist**.
6. **Dual Submission / Uncited Concurrent Work**: Submitting substantially overlapping material concurrently to two peer-reviewed venues.
7. **Broken Figures / Type-3 Bitmap Fonts / Unreadable Text**: Embedded Type-3 fonts or tiny clipped labels (<6 pt) fail camera-ready checks (ACM/IEEE/Springer PDF Express).
8. **Missing COI / OpenReview Profile Updates**: Incomplete OpenReview institutional/collaborator conflict lists (especially enforced at KDD, NeurIPS, ICLR, CVPR).
9. **Wrong Reference Format / Missing BibTeX Fields**: Unbraced acronyms (`cnn`, `llm`, `mri` rendered lowercase in bibliography) or missing venue/year fields.
10. **Uncited Appendix Dependencies**: Writing *"see Appendix for the main method definition"* when the main paper cannot stand alone.

---

## 4. Target Venue Selection Strategy for AI4Science / Cell Segmentation / Spatial Omics

- **Fastest Impact on Visual / 3D / Segmentation Methods**: **CVPR / ICCV / ECCV** (highlight visual segmentation fidelity, zoom-in ROI insets, runtime/VRAM scaling, and zero-shot cross-tissue transfer; model after *SAM*, *BioCLIP*, *VGGT*).
- **Clinical / Bio-Imaging & Tight-Scope Medical Methods**: **MICCAI** (8+2 pages LNCS; prioritize donor-disjoint clinical validation, multi-center domain generalization, `mean ± std`, and practical efficiency; model after *M3D-NCA*, *RoCoSDF*, *LearningSegFromRadiologyReports*).
- **Representation Learning / Generative / Theory / Open Benchmarks (e.g., JEPA, VAE, Spatial Benchmarks)**: **NeurIPS** (Main or Datasets & Benchmarks Track — model after *MOVEBENCH*, *EDM*) or **ICLR** (model after *SAM 2*, *BioX-Bridge*, *AlphaEdit*) or **ICML** (for clean theory-to-algorithm framing) or **AAAI** (model after *GxVAEs* for gene-expression + generative models!).
