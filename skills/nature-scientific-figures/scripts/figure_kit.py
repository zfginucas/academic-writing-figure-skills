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


def save_dual(
    fig: plt.Figure,
    stem_path: str | pathlib.Path,
    exts: Sequence[str] = ("pdf", "png"),
    dpi: int = 300,
) -> list[pathlib.Path]:
    """Save figure cleanly in both vector PDF and 300 DPI PNG formats and close."""
    stem = pathlib.Path(stem_path)
    stem.parent.mkdir(parents=True, exist_ok=True)
    saved: list[pathlib.Path] = []
    for ext in exts:
        p = stem.with_suffix(f".{ext.lstrip('.')}")
        fig.savefig(p, dpi=dpi)
        saved.append(p)
    plt.close(fig)
    return saved
