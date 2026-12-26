# Hybrid AI Sprite-Sheet + Matplotlib Vector Pipeline

Why pure AI-generated scientific diagrams fail — and why pure Matplotlib box diagrams look like amateur slides — and how combining both produces *Nature*-cover-grade clarity.

---

## 1. The Core Problem & Hybrid Solution

- **Pure AI image generation** renders gorgeous biological textures (tissue sections, organs, cellular niches, molecular receptors), **but fails badly on dense scientific text, equations, exact data points, and precise alignment** (warped letters, hallucinated numbers, unreadable fuzzy fonts on zoom).
- **Pure Matplotlib / TikZ boxes** give razor-sharp vector text and exact data, **but lack biological richness** when drawing organs, histology slides, or cellular interactions.
- **The Hybrid Solution**:
  1. Generate **100% text-free** editorial sprite sheets on a **solid pure white `#FFFFFF` background** using an image-generation model.
  2. Extract individual sprites with **border-connected flood-fill alpha matting** so interior white highlights (cell lumens, white sclera, glass slide reflections) are preserved while exterior backgrounds become 100% transparent.
  3. Composite sprites onto Matplotlib axes via `AnnotationBbox(OffsetImage(..., interpolation="lanczos"))` alongside **100% vector Matplotlib text, math, arrows, and real data plots**.

---

## 2. Prompt Engineering Rules for Text-Free Scientific Sprite Sheets

Always batch 3–8 cohesive icons onto a single grid sheet so all icons across the entire paper share **one unified editorial art style** (line weight, pastel watercolor + clean ink outline, lighting):

### Proven Prompt Blueprint
```text
Flat editorial scientific illustration sprite sheet in Nature Methods / BioRender style,
arranged cleanly in a [2x4 / 1x3] grid with wide pure white (#FFFFFF) margins between icons.
Icons: (1) [organ/mechanism 1], (2) [organ/mechanism 2], ...
Style: soft muted editorial pastel palette (slate blue #4874A6, sage teal #4A9A8E,
warm ochre #D48850, soft rose #CC6668), delicate crisp dark-slate outlines, subtle shading.
STRICT RULES:
- ABSOLUTELY NO TEXT, NO LETTERS, NO NUMBERS, NO LABELS, NO ARROWS, NO CAPTIONS anywhere.
- Pure flat solid white (#FFFFFF) background with no drop shadows, no frames, no grid lines.
- Each icon fully isolated inside its own grid cell with generous white padding.
```

**Three sprite sheets usually cover an entire biomedical paper**:
1. **Organ / Tissue Atlas Sheet (`2×4`)**: e.g., cortex, breast, colon/CRC, kidney, lung, heart, tumor biopsy, microscope glass slide.
2. **Mechanism Sheet (`1×3`)**: e.g., spatial neighborhood halo, gene excision scissors, ligand–receptor cell interface.
3. **Concept Icon Sheet (`1×3`)**: e.g., autonomous coding agent / neural workflow icon, locked data vault, multi-layer consensus tiles.

---

## 3. Why Border-Connected Flood-Fill Alpha Matting Beats Naive Thresholding

Naive `alpha = where(rgb > 240, 0, 1)` punches ugly transparent holes inside white biological interiors (e.g., glass slides, white matter cores, vesicles).

Instead, `figure_kit.crop_sprite_alpha()` uses **`scipy.ndimage.binary_propagation` seeded strictly from the four outer borders** of each cropped bounding box:
1. Mark pixels with `all(rgb > 241)` as candidate white background.
2. Seed propagation ONLY along the top, bottom, left, and right edges of the crop box.
3. Propagate through connected white pixels $\to$ ONLY exterior background becomes transparent; enclosed interior white details stay 100% opaque!
4. Compute an Euclidean distance transform (`distance_transform_edt`) for a 1.4-px anti-aliased edge feather and soften bright halo fringes (`near_bg & lum > 235`) so sprites blend seamlessly onto white or pastel panel backgrounds with zero jagged fringes.

---

## 4. Compositing & Aspect-Ratio Best Practices

- Set explicit axis limits (`ax.set_xlim(0, 10.6); ax.set_ylim(0, 6.55); ax.axis("off")`) on schematic axes so coordinate math is predictable and repeatable.
- Place sprites with `place_sprite(ax, sprite_rgba, (x, y), zoom=0.11..0.18, zorder=5)`.
- Always connect icons with subtle thin vector arrows (`lw=0.95`, `color="#64748B"`, `FancyArrowPatch` with `-|>,head_length=0.50,head_width=0.27`).
- Reserve a quiet visual hierarchy: **Sprite on top $\to$ Bold `6.2 pt` short title (2–4 words) $\to$ Regular `5.4 pt` slate subtitle (3–5 words)** — NEVER write full sentences inside schematic panels!
