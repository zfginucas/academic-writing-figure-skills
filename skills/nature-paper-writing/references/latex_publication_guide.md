# LaTeX Publication & Typesetting Craft Guide (*Nature Communications* / *Genome Biology*)

Concrete TeX Live / `pdflatex` rules learned from compiling publication-ready 16-page manuscripts and dense multi-table Supplementary Information PDFs with **0 errors and 0 Overfull `\hbox` warnings**.

---

## 1. Preventing Table Overflows (`Overfull \hbox`)

Wide multi-cohort tables are the #1 cause of ugly clipped margins in LaTeX manuscripts. Follow these three rules:

1. **Text-heavy tables (e.g., Ablation Matrix, Dataset Composition)**:
   Use `tabularx` with `\usepackage{array}` and ragged-right fixed columns to prevent stretched ugly inter-word rivers:
   ```latex
   \usepackage{tabularx,array,booktabs}
   \begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}p{2.9cm}>{\raggedright\arraybackslash}p{2.9cm}X@{}}
   ```
2. **Dense numeric multi-column tables (10+ columns)**:
   Set `\scriptsize\sffamily`, tighten `\setlength{\tabcolsep}{3.0pt}`, and wrap `\begin{tabular}...\end{tabular}` in `\resizebox{\textwidth}{!}{% ... %}` so the table scales crisply to exact text width with **0 pt overflow**.
3. **Mandatory blank line before table footnotes (CRITICAL PITFALL!)**:
   Putting `\vspace{2pt}{\raggedright\tiny ...}` immediately after `\end{tabular}` **without a blank line (`\par`)** causes LaTeX to typeset the footnote *horizontally beside the right edge of the table*! Always leave an explicit blank line:
   ```latex
     \end{tabular}

     \vspace{3pt}
     {\raggedright\tiny $^*$Table footnote text here.\par}
   \end{table}
   ```
4. **Never paste raw Unicode middle dots (`·`) or minus signs (`−`) into `pdflatex` tables**:
   Use `$|$`, `$\cdot$`, and `$-$` in math mode so `pdflatex` never drops or warns on UTF-8 glyphs.

---

## 2. BibTeX Acronym & Case Protection (`naturemag.bst`)

`naturemag.bst` automatically converts article titles to sentence case, turning `DNA`, `RNA`, `3D`, `PCA`, `AI`, `SARS-CoV-2`, and method names like `BANKSY`, `GraphST`, `SpaGCN`, `MuSpAn`, `CellVoyager`, `AlphaEvolve` into ugly lowercase (`dna`, `rna`, `3d`, `Pca`, `Ai`, `sars-cov-2`).

**Fix**: Always wrap proper nouns, method names, and acronyms inside `{...}` in `references.bib`:
```bibtex
title={{MuSpAn}: a toolbox for multiscale spatial analysis},
title={Spatiotemporal transcriptomic atlas of mouse organogenesis using {DNA} nanoball-patterned arrays},
title={The Virtual Lab of {AI} agents designs new {SARS-CoV-2} nanobodies},
```

---

## 3. Clean 4-Pass Compilation & Automated Log Audit

Always compile with `-interaction=nonstopmode -halt-on-error` and inspect the `.log` automatically:

```bash
# Main manuscript (with bibliography)
pdflatex -interaction=nonstopmode -halt-on-error Main.tex
bibtex Main
pdflatex -interaction=nonstopmode -halt-on-error Main.tex
pdflatex -interaction=nonstopmode -halt-on-error Main.tex

# Supplementary Information
pdflatex -interaction=nonstopmode -halt-on-error SI.tex
pdflatex -interaction=nonstopmode -halt-on-error SI.tex
```

**Mandatory log gate** (zero tolerance):
- `^!` (TeX error): **must be 0**
- `Undefined` / `Warning: Reference` / `Warning: Citation`: **must be 0**
- `Overfull \hbox` (> 10 pt): **must be 0** (aim for 0 pt across the entire document!)

---

## 4. Mandatory Visual PDF Page-by-Page QA

Even a 0-warning `.log` can hide layout blemishes (floating footnotes beside narrow tables, orphaned section headers, tight figure captions, ugly word breaks). Always render and visually inspect **every page** of both Main PDF and SI PDF before final git commit, and remove transient build files (`.aux`, `.bbl`, `.blg`, `.log`, `.out`) before committing.
