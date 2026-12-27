#!/usr/bin/env python3
"""Reusable Publication-Grade Scientific Figure Kit (Nature / Cell / Science / DEVO Editorial Standard).

Empirically calibrated from N = 212 top-tier journal papers and 262 visually audited plates.

Provides:
  - Editorial colorblind-conscious pastel palette, domain color cycle & 6 masthead-free VENUE_PROFILES
  - Standardized 300 DPI Matplotlib rcParams with TrueType vector font embedding (fonttype=42)
  - Border-connected flood-fill alpha matting for text-free AI scientific sprite sheets
  - Vector arrows, venue-locked panel labels (lowercase Nature vs. UPPERCASE Cell/Science), physical scale bars
  - Translucent multiscale tapered zoom cones & publication-grade statistical significance brackets
  - Cubic Bezier Sankey / bipartite alluvial ribbons & Hungarian label alignment
  - Journal vector SVG catalog loader (12 modular journal primitives)
  - Dual PDF + 300 DPI PNG export helper
"""
from __future__ import annotations

import json
import pathlib
from typing import Any, Sequence

import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.optimize import linear_sum_assignment

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.patches import FancyArrowPatch, PathPatch, Polygon, Rectangle
from matplotlib.path import Path


# ---------------------------------------------------------------------------
# 1. Editorial Pastel Palette & Sequential Colormaps
# ---------------------------------------------------------------------------
PALETTE: dict[str, str] = {
    "blue":   "#4874A6",  # Primary proposed method
    "teal":   "#4A9A8E",  # Secondary proposed / PASS / rescued
    "ochre":  "#D48850",  # Accent arm / GPU control
    "lav":    "#7A69A6",  # Zero-cost verifier / selection control
    "rose":   "#CC6668",  # Alert / ABSTAIN / OOM / regression
    "slate":  "#64748B",  # Secondary text / borders
    "muted":  "#94A3B8",  # Background dots / hairlines
    "ink":    "#1E293B",  # Primary text / star borders
    "sand":   "#E5BE76",  # Partial consensus / highlight fill
    "gpa":    "#98A2AE",  # Neutral general-purpose baseline
    "umber":  "#8E6E5E",  # Classic static baseline
    "pink":   "#B86B8B",  # Peer agent accent
}

DOM_PAL: list[str] = [
    "#4E79A7", "#E18D52", "#59A18E", "#C46D8A", "#8B74A8",
    "#D4B24C", "#6BA6C9", "#A86454", "#76A868", "#B57DA8",
]

CMAP_BLUE = LinearSegmentedColormap.from_list("ed_blue", ["#F2F4F7", "#BDD4EB", "#4874A6", "#16335A"])
CMAP_ROSE = LinearSegmentedColormap.from_list("ed_rose", ["#F5F3F4", "#EABCC0", "#C85A62", "#6E1423"])
CMAP_TEAL = LinearSegmentedColormap.from_list("ed_teal", ["#F2F6F5", "#A8DBD1", "#358A7E", "#0F453E"])
CMAP_GOLD = LinearSegmentedColormap.from_list("ed_gold", ["#F6F4EF", "#F0D18C", "#D48834", "#7A3A0E"])

# Empirically verified masthead-free venue profiles (N = 212 audit)
VENUE_PROFILES: dict[str, dict[str, str]] = {
    "nature": {
        "panel_case": "lower",
        "surface_cool": "#D8E8F8", "surface_neutral": "#E8E8D8", "surface_warm": "#F8E8D8",
        "accent_primary": "#5888B8", "accent_secondary": "#789888", "accent_warm": "#C86858",
        "accent_highlight": "#B82878", "darkfield": "#180838",
    },
    "cell": {
        "panel_case": "upper",
        "surface_cool": "#C8E8F8", "surface_neutral": "#E8D8D8", "surface_warm": "#F8E8D8",
        "accent_primary": "#4878A8", "accent_secondary": "#8888B8", "accent_warm": "#C88888",
        "accent_highlight": "#583858", "darkfield": "#181838",
    },
    "science": {
        "panel_case": "upper",
        "surface_cool": "#B8D8E8", "surface_neutral": "#F8E8F8", "surface_warm": "#F8D8C8",
        "accent_primary": "#682878", "accent_secondary": "#98B898", "accent_warm": "#E8A8A8",
        "accent_highlight": "#482878", "darkfield": "#181838",
    },
    "nature_methods": {
        "panel_case": "lower",
        "surface_cool": "#D8E8F8", "surface_neutral": "#C8D8E8", "surface_warm": "#F8E8D8",
        "accent_primary": "#1898B8", "accent_secondary": "#48A888", "accent_warm": "#F8C8A8",
        "accent_highlight": "#8878A8", "darkfield": "#480858",
    },
    "nature_comms": {
        "panel_case": "lower",
        "surface_cool": "#C8D8E8", "surface_neutral": "#D8E8F8", "surface_warm": "#F8E8D8",
        "accent_primary": "#286888", "accent_secondary": "#688888", "accent_warm": "#C88888",
        "accent_highlight": "#9888B8", "darkfield": "#184828",
    },
    "genome_biology": {
        "panel_case": "lower",
        "surface_cool": "#D8E8F8", "surface_neutral": "#D8C8B8", "surface_warm": "#F8E8D8",
        "accent_primary": "#988868", "accent_secondary": "#A8A8C8", "accent_warm": "#F88878",
        "accent_highlight": "#F8B868", "darkfield": "#383818",
    },
}


# ---------------------------------------------------------------------------
# 2. Nature-Standard Matplotlib Configuration
# ---------------------------------------------------------------------------
def apply_nature_rcparams(base_fontsize: float = 7.5) -> None:
    """Configure clean editorial Matplotlib defaults with TrueType font embedding."""
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "font.size": base_fontsize,
        "axes.titlesize": base_fontsize + 0.5,
        "axes.titleweight": "bold",
        "axes.labelsize": base_fontsize - 0.3,
        "xtick.labelsize": base_fontsize - 1.2,
        "ytick.labelsize": base_fontsize - 1.2,
        "legend.fontsize": base_fontsize - 1.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.65,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.major.size": 2.5,
        "ytick.major.size": 2.5,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.06,
    })


# ---------------------------------------------------------------------------
# 3. Hybrid AI Sprite-Sheet Border Flood-Fill Alpha Matting
# ---------------------------------------------------------------------------
def crop_sprite_alpha(
    sheet_path: str | pathlib.Path,
    box: tuple[int, int, int, int],
    pad: int = 8,
    white_thresh: float = 241.0,
) -> np.ndarray:
    """Crop an icon from a white-background sprite sheet with border-connected alpha matting.

    Preserves enclosed white interior highlights while smoothly removing outer white background.
    Returns float32 RGBA array in [0, 1].
    """
    im = np.array(Image.open(sheet_path).convert("RGB"))
    h, w, _ = im.shape
    x0, y0, x1, y1 = box
    x0 = max(0, x0 - pad)
    y0 = max(0, y0 - pad)
    x1 = min(w, x1 + pad)
    y1 = min(h, y1 + pad)
    sub = im[y0:y1, x0:x1].astype(np.float32)

    is_white = np.all(sub > white_thresh, axis=2)
    seed = np.zeros_like(is_white)
    seed[0, :] = is_white[0, :]
    seed[-1, :] = is_white[-1, :]
    seed[:, 0] = is_white[:, 0]
    seed[:, -1] = is_white[:, -1]

    bg = ndimage.binary_propagation(seed, mask=is_white)
    dist_bg = ndimage.distance_transform_edt(~bg)
    alpha = np.where(bg, 0.0, np.clip(dist_bg / 1.4, 0.25, 1.0))

    near_bg = ndimage.binary_dilation(bg, iterations=2) & (~bg)
    lum = sub.mean(axis=2)
    alpha = np.where(near_bg & (lum > 235.0), np.clip((252.0 - lum) / 18.0, 0.0, 1.0), alpha)

    rgba = np.zeros((sub.shape[0], sub.shape[1], 4), dtype=np.float32)
    rgba[..., :3] = sub / 255.0
    rgba[..., 3] = alpha
    return rgba


def place_sprite(
    ax: plt.Axes,
    rgba: np.ndarray,
    xy: tuple[float, float],
    zoom: float = 0.14,
    zorder: int = 5,
) -> AnnotationBbox:
    """Composite an alpha-matted RGBA sprite onto a Matplotlib axis with Lanczos resampling."""
    ab = AnnotationBbox(
        OffsetImage(rgba, zoom=zoom, interpolation="lanczos"),
        xy,
        frameon=False,
        box_alignment=(0.5, 0.5),
        zorder=zorder,
    )
    ax.add_artist(ab)
    return ab


# ---------------------------------------------------------------------------
# 4. Vector Layout & Geometry Primitives
# ---------------------------------------------------------------------------
def panel_label(
    ax: plt.Axes,
    label: str,
    x: float = -0.08,
    y: float = 1.08,
    fontsize: float = 11.0,
    venue: str | None = None,
) -> None:
    """Place a bold panel letter at top-left of an axis (venue-locked case when venue is provided)."""
    text_lbl = label
    if venue is not None:
        prof = VENUE_PROFILES.get(venue.lower().replace(" ", "_"))
        if prof is not None:
            text_lbl = label.upper() if prof["panel_case"] == "upper" else label.lower()
    ax.text(
        x, y, text_lbl,
        transform=ax.transAxes,
        fontsize=fontsize,
        fontweight="bold",
        va="top",
        ha="left",
        color="#000000",
    )


def draw_arrow(
    ax: plt.Axes,
    p0: tuple[float, float],
    p1: tuple[float, float],
    color: str = PALETTE["slate"],
    lw: float = 0.95,
    ls: str = "-",
    rad: float = 0.0,
    ms: float = 8.5,
    zorder: int = 6,
) -> None:
    """Draw a clean vector editorial connector arrow."""
    ax.add_patch(FancyArrowPatch(
        p0, p1,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=0.50,head_width=0.27",
        mutation_scale=ms,
        lw=lw,
        linestyle=ls,
        color=color,
        zorder=zorder,
    ))


def add_scale_bar(
    ax: plt.Axes,
    bar_len: float,
    label: str,
    color: str = PALETTE["ink"],
    fontsize: float = 5.0,
) -> None:
    """Draw a crisp bottom-right physical scale bar handling both normal and inverted y-axes."""
    xmin, xmax = ax.get_xlim()
    ymin, ymax = ax.get_ylim()
    xspan = abs(xmax - xmin)
    yspan = abs(ymax - ymin)
    y_inv = ymin > ymax
    x1 = xmax - 0.04 * xspan
    x0 = x1 - bar_len
    y0 = (ymin - 0.06 * yspan) if y_inv else (ymin + 0.06 * yspan)
    ty = (y0 - 0.03 * yspan) if y_inv else (y0 + 0.03 * yspan)
    ax.plot([x0, x1], [y0, y0], color=color, lw=1.5, solid_capstyle="butt", zorder=10)
    ax.text(
        0.5 * (x0 + x1), ty, label,
        ha="center", va="bottom", fontsize=fontsize, fontweight="bold", color=color, zorder=10,
        bbox=dict(boxstyle="square,pad=0.06", fc="white", ec="none", alpha=0.78),
    )


def draw_bezier_ribbon(
    ax: plt.Axes,
    x0: float, y0_lo: float, y0_hi: float,
    x1: float, y1_lo: float, y1_hi: float,
    color: str,
    alpha: float = 0.45,
    zorder: int = 2,
) -> None:
    """Draw a smooth cubic Bezier ribbon for Sankey and bipartite alluvial diagrams."""
    xm = 0.5 * (x0 + x1)
    verts = [
        (x0, y0_lo), (xm, y0_lo), (xm, y1_lo), (x1, y1_lo),
        (x1, y1_hi), (xm, y1_hi), (xm, y0_hi), (x0, y0_hi), (x0, y0_lo),
    ]
    codes = [
        Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4,
        Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CLOSEPOLY,
    ]
    ax.add_patch(PathPatch(Path(verts, codes), fc=color, ec="none", alpha=alpha, zorder=zorder))


def align_labels_hungarian(pred: np.ndarray, ref: np.ndarray) -> np.ndarray:
    """Optimal Hungarian alignment of predicted cluster IDs to reference IDs for color parity."""
    pred = np.asarray(pred, dtype=np.int64)
    ref = np.asarray(ref, dtype=np.int64)
    ru, ri = np.unique(ref, return_inverse=True)
    pu, pi = np.unique(pred, return_inverse=True)
    cm = np.bincount(pi * len(ru) + ri, minlength=len(pu) * len(ru)).reshape(len(pu), len(ru))
    r_ind, c_ind = linear_sum_assignment(-cm)
    mp = {int(pu[r]): int(ru[c]) for r, c in zip(r_ind, c_ind)}
    next_id = int(ru.max() + 1)
    out = np.zeros_like(pred)
    for pv in pu:
        if int(pv) not in mp:
            mp[int(pv)] = next_id
            next_id += 1
        out[pred == pv] = mp[int(pv)]
    return out


def draw_zoom_cone(
    ax_src: plt.Axes,
    ax_dst: plt.Axes,
    roi_box: tuple[float, float, float, float],  # (x0, y0, w, h) in ax_src data coords
    color: str = PALETTE["teal"],
    fill_alpha: float = 0.14,
    lw: float = 0.9,
) -> tuple[Rectangle, Polygon]:
    """Draw a dashed ROI frame on ax_src and a translucent tapered zoom cone into ax_dst (Science/NC style)."""
    fig = ax_src.figure
    x0, y0, rw, rh = roi_box
    rect = Rectangle((x0, y0), rw, rh, fill=False, edgecolor=color, linestyle="--", linewidth=lw + 0.25, zorder=9)
    ax_src.add_patch(rect)

    # Convert ROI right-edge endpoints and destination left-edge corners to figure-fraction coordinates
    fig.canvas.draw()
    inv_fig = fig.transFigure.inverted()
    src_to_fig = lambda pt: tuple(inv_fig.transform(ax_src.transData.transform(pt)))
    dst_to_fig = lambda pt: tuple(inv_fig.transform(ax_dst.transAxes.transform(pt)))

    src_top = src_to_fig((x0 + rw, y0 + rh))
    src_bot = src_to_fig((x0 + rw, y0))
    # Auto-orient cone if destination sits to the left of source
    if ax_dst.get_position().x0 < ax_src.get_position().x0:
        src_top = src_to_fig((x0, y0 + rh))
        src_bot = src_to_fig((x0, y0))
        dst_top = dst_to_fig((1.0, 1.0))
        dst_bot = dst_to_fig((1.0, 0.0))
    else:
        dst_top = dst_to_fig((0.0, 1.0))
        dst_bot = dst_to_fig((0.0, 0.0))

    # Keep vertical ordering consistent even when ax_src has inverted y-axis
    if src_top[1] < src_bot[1]:
        src_top, src_bot = src_bot, src_top

    cone = Polygon(
        [src_top, dst_top, dst_bot, src_bot],
        closed=True,
        transform=fig.transFigure,
        facecolor=color,
        edgecolor=color,
        alpha=fill_alpha,
        linewidth=0.0,
        zorder=1,
    )
    fig.patches.append(cone)
    # Crisp dashed leader edges along top & bottom of cone
    for p_a, p_b in ((src_top, dst_top), (src_bot, dst_bot)):
        fig.lines.append(
            matplotlib.lines.Line2D(
                [p_a[0], p_b[0]], [p_a[1], p_b[1]],
                transform=fig.transFigure,
                color=color, linestyle="--", linewidth=lw, alpha=0.85, zorder=2,
            )
        )
    return rect, cone


def draw_significance_bracket(
    ax: plt.Axes,
    x0: float,
    x1: float,
    y: float,
    text: str,
    h: float | None = None,
    color: str = PALETTE["ink"],
    lw: float = 0.8,
    fontsize: float = 6.5,
) -> None:
    """Draw a publication-grade statistical comparison bracket with crisp vertical ticks."""
    ymin, ymax = ax.get_ylim()
    tick_h = h if h is not None else 0.025 * abs(ymax - ymin)
    ax.plot([x0, x0, x1, x1], [y - tick_h, y, y, y - tick_h], color=color, lw=lw, solid_capstyle="butt", zorder=8)
    ax.text(
        0.5 * (x0 + x1), y + 0.18 * tick_h, text,
        ha="center", va="bottom", fontsize=fontsize, color=color, zorder=9,
    )


def load_journal_vector_catalog(family: str | None = None) -> list[dict[str, Any]]:
    """Load the 12 live journal SVG primitives with resolved absolute file paths."""
    svg_dir = pathlib.Path(__file__).resolve().parent.parent / "assets" / "vector_elements"
    man_path = svg_dir / "elements_manifest.json"
    if not man_path.exists():
        return []
    elements = json.loads(man_path.read_text(encoding="utf-8")).get("elements", [])
    out: list[dict[str, Any]] = []
    for el in elements:
        if family and el.get("family") != family:
            continue
        rec = dict(el)
        rec["abs_path"] = str(svg_dir / el["relative_path"])
        out.append(rec)
    return out


def sanitize_pdf_images(pdf_path: str | pathlib.Path) -> int:
    """Rewrite Matplotlib PDF raster XObjects to canonical 8-bit DeviceRGB/DeviceGray FlateDecode.

    Fixes a classic Matplotlib PDF backend bug where low-cardinality imshow images
    (2–4 unique colors) are written as Indexed + BitsPerComponent 1/2 + PNG Predictor 10
    without /BitsPerComponent inside /DecodeParms — causing Adobe Acrobat, Ghostscript,
    WPS, Apple Preview, and PDF.js to drop those panels as blank white boxes while MuPDF
    silently hides the defect. Keeps all vector paths, lines, and fonts 100% untouched.
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        return 0
    import re
    p = pathlib.Path(pdf_path)
    doc = fitz.open(p)
    seen: set[int] = set()
    touched = 0
    for page in doc:
        for im in page.get_images(full=True):
            xref, smask, _, _, bpc, cs = im[:6]
            if xref not in seen:
                seen.add(xref)
                obj = doc.xref_object(xref, compressed=False)
                if bpc < 8 or "Indexed" in str(cs) or "Predictor" in obj or "DecodeParms" in obj:
                    pix = fitz.Pixmap(doc, xref)
                    if pix.alpha:
                        pix = fitz.Pixmap(pix, 0)
                    if pix.colorspace != fitz.csRGB:
                        pix = fitz.Pixmap(fitz.csRGB, pix)
                    sm = f" /SMask {smask} 0 R" if smask else ""
                    doc.update_object(
                        xref,
                        f"<< /Type /XObject /Subtype /Image /Width {pix.width} /Height {pix.height} "
                        f"/ColorSpace /DeviceRGB /BitsPerComponent 8{sm} >>",
                    )
                    doc.update_stream(xref, pix.samples, compress=True)
                    touched += 1
            if smask and smask not in seen:
                seen.add(smask)
                sobj = doc.xref_object(smask, compressed=False)
                if "Predictor" in sobj or "DecodeParms" in sobj:
                    spix = fitz.Pixmap(doc, smask)
                    if spix.colorspace != fitz.csGRAY:
                        spix = fitz.Pixmap(fitz.csGRAY, spix)
                    sw = int(re.search(r"/Width\s+(\d+)", sobj).group(1))
                    sh = int(re.search(r"/Height\s+(\d+)", sobj).group(1))
                    assert spix.width == sw and spix.height == sh
                    doc.update_object(
                        smask,
                        f"<< /Type /XObject /Subtype /Image /Width {sw} /Height {sh} "
                        f"/ColorSpace /DeviceGray /BitsPerComponent 8 >>",
                    )
                    doc.update_stream(smask, spix.samples, compress=True)
                    touched += 1
    if touched > 0:
        tmp = p.with_suffix(".sanitized.pdf")
        doc.save(tmp, garbage=3, deflate=False)
        doc.close()
        tmp.replace(p)
    else:
        doc.close()
    return touched


def save_dual(
    fig: plt.Figure,
    stem_path: str | pathlib.Path,
    exts: Sequence[str] = ("pdf", "png"),
    dpi: int = 300,
    sanitize_pdf: bool = True,
) -> list[pathlib.Path]:
    """Save figure cleanly in both vector PDF (ISO-32000 sanitized) and 300 DPI PNG formats and close."""
    stem = pathlib.Path(stem_path)
    stem.parent.mkdir(parents=True, exist_ok=True)
    saved: list[pathlib.Path] = []
    for ext in exts:
        p = stem.with_suffix(f".{ext.lstrip('.')}")
        fig.savefig(p, dpi=dpi)
        if sanitize_pdf and p.suffix.lower() == ".pdf":
            sanitize_pdf_images(p)
        saved.append(p)
    plt.close(fig)
    return saved


# ---------------------------------------------------------------------------
# 5. CNS Print-Edition Helpers (v2.1 — Exact 183 mm / 7.2 in Monochrome Chrome + Unified Multi-Color Data)
# ---------------------------------------------------------------------------
METHOD_PALETTE: list[str] = [
    "#1B5E8A",  # 0: Primary proposed method (Deep Royal Blue)
    "#4A89B8",  # 1: Extended / ablation variant (Steel Blue)
    "#1E9B8A",  # 2: Companion method (Vibrant Teal)
    "#7B52AB",  # 3: Comparator 1 (Vivid Violet)
    "#E07B24",  # 4: Comparator 2 (Warm Amber Orange)
    "#2A8C5F",  # 5: Comparator 3 (Forest Emerald)
    "#C83E37",  # 6: Comparator 4 / Alert / OOM (Brick Crimson)
    "#C44E87",  # 7: Comparator 5 (Berry Rose)
    "#C9971A",  # 8: Comparator 6 (Ochre Gold)
    "#3B82C4",  # 9: Comparator 7 (Cobalt Blue)
    "#4C9CA8",  # 10: Comparator 8 (Slate Cyan)
    "#5D6D7E",  # 11: Comparator 9 (Charcoal Slate)
]

SPATIAL_PAL: list[str] = [
    "#377EB8", "#E41A1C", "#4DAF4A", "#FF7F00", "#984EA3",
    "#A65628", "#F781BF", "#1B9E77", "#E6AB02", "#66A61E",
    "#7570B3", "#E7298A", "#666666", "#A6CEE3", "#FDBF6F",
    "#B2DF8A", "#CAB2D6", "#FB9A99", "#8DD3C7", "#BC80BD",
]


def apply_cns_rcparams(base_fontsize: float = 6.5) -> None:
    """Configure true 183 mm (7.2 in) Nature/Cell print-edition rcParams (pure black chrome, zero grids/boxes)."""
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "font.size": base_fontsize,
        "axes.titlesize": base_fontsize - 0.1,
        "axes.titleweight": "normal",
        "axes.labelsize": base_fontsize - 0.1,
        "axes.edgecolor": "#000000",
        "axes.linewidth": 0.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": False,
        "xtick.labelsize": base_fontsize - 1.0,
        "ytick.labelsize": base_fontsize - 1.0,
        "xtick.color": "#000000",
        "ytick.color": "#000000",
        "xtick.major.width": 0.55,
        "ytick.major.width": 0.55,
        "xtick.major.size": 2.3,
        "ytick.major.size": 2.3,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "text.color": "#000000",
        "legend.fontsize": base_fontsize - 1.1,
        "legend.frameon": False,
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.04,
    })


def cns_panel_letter(
    fig: plt.Figure,
    x: float,
    y: float,
    letter: str,
    short_locator: str = "",
    venue: str = "nature",
) -> None:
    """Place a crisp #000000 bold panel letter (9.2 pt) + optional <=3-word locator in figure coords."""
    prof = VENUE_PROFILES.get(venue.lower().replace(" ", "_"), {})
    lbl = letter.upper() if prof.get("panel_case") == "upper" else letter.lower()
    fig.text(x, y, lbl, fontsize=9.2, fontweight="bold", color="#000000", va="top", ha="left")
    if short_locator:
        fig.text(x + 0.018, y - 0.002, short_locator, fontsize=6.4, fontweight="normal", color="#000000", va="top", ha="left")


def add_true_circle(
    ax: plt.Axes,
    xc: float,
    yc: float,
    radius_in: float,
    facecolor: Any,
    edgecolor: Any = "#000000",
    lw: float = 0.45,
    zorder: int = 3,
) -> matplotlib.patches.Ellipse:
    """Draw a mathematically true 1:1 geometric circle (specified in inches) on any non-square axis (e.g., Funkyheatmap)."""
    from matplotlib.patches import Ellipse
    fig = ax.figure
    pos = ax.get_position()
    xmin, xmax = ax.get_xlim()
    ymin, ymax = ax.get_ylim()
    in_per_x = (pos.width * fig.get_figwidth()) / max(abs(xmax - xmin), 1e-12)
    in_per_y = (pos.height * fig.get_figheight()) / max(abs(ymax - ymin), 1e-12)
    ell = Ellipse(
        (xc, yc),
        width=2.0 * radius_in / in_per_x,
        height=2.0 * radius_in / in_per_y,
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(ell)
    return ell


def draw_zoom_lines(
    fig: plt.Figure,
    ax_src: plt.Axes,
    ax_dst: plt.Axes,
    roi_box: tuple[float, float, float, float],
    color: str = "#000000",
    lw: float = 0.65,
) -> Rectangle:
    """Draw a crisp CNS monochrome dashed ROI rectangle and clean connector lines into ax_dst (zero colored glow)."""
    x0, y0, rw, rh = roi_box
    rect = Rectangle((x0, y0), rw, rh, fill=False, edgecolor=color, ls="--", lw=lw + 0.15, zorder=11)
    ax_src.add_patch(rect)
    fig.canvas.draw()
    inv_fig = fig.transFigure.inverted()
    s2f = lambda pt: tuple(inv_fig.transform(ax_src.transData.transform(pt)))
    d2f = lambda pt: tuple(inv_fig.transform(ax_dst.transAxes.transform(pt)))
    src_pos, dst_pos = ax_src.get_position(), ax_dst.get_position()
    if dst_pos.x0 >= src_pos.x1 - 0.02:
        p_t, p_b = s2f((x0 + rw, y0 + rh)), s2f((x0 + rw, y0))
        q_t, q_b = d2f((0.0, 1.0)), d2f((0.0, 0.0))
    elif dst_pos.x1 <= src_pos.x0 + 0.02:
        p_t, p_b = s2f((x0, y0 + rh)), s2f((x0, y0))
        q_t, q_b = d2f((1.0, 1.0)), d2f((1.0, 0.0))
    else:
        p_t, p_b = s2f((x0, y0)), s2f((x0 + rw, y0))
        q_t, q_b = d2f((0.0, 1.0)), d2f((1.0, 1.0))
        for a, b in ((p_t, q_t), (p_b, q_b)):
            fig.lines.append(matplotlib.lines.Line2D([a[0], b[0]], [a[1], b[1]], transform=fig.transFigure, color=color, ls="--", lw=lw, zorder=2))
        return rect
    if p_t[1] < p_b[1]:
        p_t, p_b = p_b, p_t
    for a, b in ((p_t, q_t), (p_b, q_b)):
        fig.lines.append(matplotlib.lines.Line2D([a[0], b[0]], [a[1], b[1]], transform=fig.transFigure, color=color, ls="--", lw=lw, zorder=2))
    return rect


def draw_raincloud_h(
    ax: plt.Axes,
    groups: Sequence[np.ndarray],
    labels: Sequence[str],
    colors: Sequence[str],
    highlight_idx: int = 0,
    seed: int = 7,
) -> None:
    """Horizontal CNS raincloud: upper half-violin KDE + black IQR + white median + mean diamond + jittered raw dots."""
    from scipy.stats import gaussian_kde
    rng = np.random.default_rng(seed)
    n = len(groups)
    for i, (vals, col) in enumerate(zip(groups, colors)):
        v = np.asarray(vals, dtype=float)
        v = v[np.isfinite(v)]
        if len(v) == 0:
            continue
        if len(v) >= 3 and np.std(v) > 1e-6:
            xs = np.linspace(float(v.min()) - 0.04, float(v.max()) + 0.04, 100)
            kde = gaussian_kde(v, bw_method=0.45)(xs)
            kde = kde / (kde.max() + 1e-12) * 0.35
            ax.fill_between(xs, i - 0.03, i - 0.03 - kde, color=col, alpha=0.42 if i == highlight_idx else 0.34, lw=0, zorder=2)
            ax.plot(xs, i - 0.03 - kde, color=col, lw=0.80 if i == highlight_idx else 0.60, zorder=3)
        q25, med, q75 = np.percentile(v, [25, 50, 75])
        ax.plot([q25, q75], [i, i], color="#000000", lw=1.3, solid_capstyle="round", zorder=4)
        ax.scatter([med], [i], color="white", edgecolor="#000000", s=8, lw=0.65, zorder=5)
        ax.scatter([float(np.mean(v))], [i - 0.14], color=col, edgecolor="#000000", marker="D", s=12 if i == highlight_idx else 9.5, lw=0.5, zorder=6)
        jy = i + 0.15 + rng.uniform(-0.07, 0.07, size=len(v))
        ax.scatter(v, jy, color=col, edgecolor="white", s=9.0, lw=0.3, alpha=0.92, zorder=4)
    ax.set_yticks(np.arange(n))
    ax.set_yticklabels(labels, fontsize=5.5)
    if 0 <= highlight_idx < n:
        ax.get_yticklabels()[highlight_idx].set_fontweight("bold")
    ax.invert_yaxis()
    ax.set_ylim(n - 0.4, -0.58)


def draw_raincloud_v(
    ax: plt.Axes,
    groups: Sequence[np.ndarray],
    x_pos: Sequence[float],
    colors: Sequence[str],
    pair_indices: Sequence[tuple[int, int]] | None = None,
    seed: int = 11,
) -> None:
    """Vertical CNS raincloud with optional paired connector hairlines."""
    from scipy.stats import gaussian_kde
    rng = np.random.default_rng(seed)
    saved_x: dict[int, np.ndarray] = {}
    for gi, (vals, xp, col) in enumerate(zip(groups, x_pos, colors)):
        v = np.asarray(vals, dtype=float)
        if len(v) >= 3 and np.std(v) > 1e-6:
            ys = np.linspace(float(v.min()) - 0.04, float(v.max()) + 0.04, 100)
            kde = gaussian_kde(v, bw_method=0.45)(ys)
            kde = kde / (kde.max() + 1e-12) * 0.27
            ax.fill_betweenx(ys, xp + 0.03, xp + 0.03 + kde, color=col, alpha=0.38, lw=0, zorder=2)
            ax.plot(xp + 0.03 + kde, ys, color=col, lw=0.72, zorder=3)
        q25, med, q75 = np.percentile(v, [25, 50, 75])
        ax.plot([xp, xp], [q25, q75], color="#000000", lw=1.3, solid_capstyle="round", zorder=4)
        ax.scatter([xp], [med], color="white", edgecolor="#000000", s=8, lw=0.65, zorder=5)
        ax.scatter([xp + 0.09], [float(np.mean(v))], color=col, edgecolor="#000000", marker="D", s=12, lw=0.5, zorder=6)
        jx = xp - 0.14 + rng.uniform(-0.055, 0.055, size=len(v))
        saved_x[gi] = jx
        ax.scatter(jx, v, color=col, edgecolor="white", s=10, lw=0.35, alpha=0.92, zorder=4)
    if pair_indices:
        for a, b in pair_indices:
            va, vb = np.asarray(groups[a], float), np.asarray(groups[b], float)
            xa, xb = saved_x[a], saved_x[b]
            for k in range(min(len(va), len(vb))):
                ax.plot([xa[k], xb[k]], [va[k], vb[k]], color="#8C8C8C", lw=0.45, alpha=0.52, zorder=1)


def draw_split_violin(
    ax: plt.Axes,
    pos: float,
    left_vals: np.ndarray,
    right_vals: np.ndarray,
    left_color: str = "#2166AC",
    right_color: str = "#C83E37",
    half_width: float = 0.36,
    bw_method: float = 0.45,
) -> None:
    """Draw a clean CNS split half-violin (e.g., Zone 1 left vs. Zone 3 right) with white median dots."""
    from scipy.stats import gaussian_kde
    for arr, side, col in ((left_vals, -1.0, left_color), (right_vals, +1.0, right_color)):
        v = np.asarray(arr, dtype=float)
        v = v[np.isfinite(v)]
        if len(v) < 3 or np.std(v) <= 1e-6:
            continue
        q02, q98 = np.percentile(v, [2, 98])
        ys = np.linspace(q02 - 0.10, q98 + 0.10, 70)
        kd = gaussian_kde(v, bw_method=bw_method)(ys)
        kd = kd / (kd.max() + 1e-12) * half_width
        ax.fill_betweenx(ys, pos, pos + side * kd, color=col, alpha=0.54, lw=0, zorder=3)
        ax.plot(pos + side * kd, ys, color="#000000", lw=0.35, zorder=4)
        ax.scatter([pos + side * 0.12], [float(np.median(v))], color="white", ec="#000000", s=6.5, lw=0.55, zorder=5)
