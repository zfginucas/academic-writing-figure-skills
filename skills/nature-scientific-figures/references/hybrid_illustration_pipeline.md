# Flat Vector Geometry First — Strict Scope for Optional AI Scientific Sprites

Lessons learned from auditing real *Nature* / *Cell* / *Science* (CNS) plates (`J002`, `J003`, `J014`, `J021`, `J023`, `J034`) against over-decorated BioRender/AI-sprite drafts.

---

## 1. Core Rule: Flat Vector Geometry & Real Data First (Zero 3D Watercolor Clipart!)

In published CNS articles, **>90% of conceptual and mechanism panels are built from crisp flat 2D vector geometry, pure monochrome anatomical line contours, banded data matrices, and real microscopy/histology** — NOT 3D shaded watercolor icons.

| Concept Type | NEVER Use AI 3D Watercolor Icons | Authentic CNS Visual Encoding |
| :--- | :--- | :--- |
| GPU streaming / chunked memory | 3D blue GPU chip, glowing server rack | **Flat striped $N\times d$ matrix sliced into $B$-row chunks** vs. $N\times N$ dense square + escalating RAM bars (`J021`, `J023`) |
| Non-circular gene excision / zero leakage | 3D golden padlock, vault, scissors | **Flat genomic panel bar** (`4,906 input genes` grey + `95 excised (0%)` crimson segment, `J003` Fig. 7A style) |
| Monotone variational energy / optimization | 3D glass bowl with glowing marble | **Flat 4-node cyclic graph** `(v → u → Θ → Q)` with `ΔJ ≤ 0` or crisp mini monotone decay curve |
| Anatomical organ/tissue context (brain, lobule, cortex) | Soft shaded 3D watercolor sticker | **Pure `#000000` flat anatomical contour line art** (e.g., Allen CCF brain outline, hexagonal hepatic lobule with portal/central markers, layered cortical cross-section with crisp shaded flat cells) |
| Cell-to-cell signaling / L–R interface | Glossy 3D sphere cartoon | **Flat 2-cell schematic** (crisp `#000000`-outlined circles + nuclei + dashed boundary line + black arrow) paired with real cross-boundary expression curves |

---

## 2. When Optional Text-Free Flat 2D Sprites Are Appropriate

Generate a text-free sprite sheet **ONLY** when an overview plate genuinely requires recognizable whole-organism or complex organ silhouettes (e.g., *Cell* Graphical Abstract or a multi-organ clinical cohort wheel where hand-coding 8 Bezier organ silhouettes in Matplotlib would look crude):

1. **Strict Style Lock**: Prompt for **pure flat 2D editorial line-art / flat vector** (NO 3D shading, NO watercolor wash, NO drop shadows, NO gradients, NO frames) on solid `#FFFFFF` white.
2. **100% Text-Free**: Strictly forbid any text, letters, numbers, labels, or arrows inside the generated image — render all text as crisp vector Matplotlib typography.
3. **Serial Generation (Avoid 503 Capacity Errors)**: Always invoke image-generation subagents **1 at a time serially** (not 3–4 in parallel) using standard aspect ratios (`16:9` or `1:1`).
4. **Border-Connected Flood-Fill Alpha Matting**: Always strip `#FFFFFF` exterior backgrounds via `figure_kit.crop_sprite_alpha()` (seeded strictly from the 4 outer crop borders via `scipy.ndimage.binary_propagation`) so enclosed white biological lumens stay opaque while outer borders blend cleanly with zero white boxes.

---

## 3. Proven Flat-2D Prompt Blueprint (Only When Genuinely Needed)

```text
Minimalist flat 2D scientific line-art icon sheet in Nature / Cell Art Department style,
arranged cleanly in a [2x4 / 1x3] grid with wide pure white (#FFFFFF) margins between icons.
Icons: (1) [organ 1], (2) [organ 2], ...
Style: crisp thin black (#000000) outlines, flat unshaded solid fills (muted navy/coral/sage),
zero 3D rendering, zero gradients, zero watercolor texture, zero drop shadows.
STRICT RULES:
- ABSOLUTELY NO TEXT, NO LETTERS, NO NUMBERS, NO ARROWS, NO LABELS anywhere.
- Pure flat solid white (#FFFFFF) background with no frames or grid lines.
- Each icon isolated inside its grid cell with generous white padding.
```
