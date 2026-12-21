#!/usr/bin/env python3
"""
Yibai Studio — Free STEM Visual Explainer Teaser (MIT License)
05: Hofstadter Butterfly Fractal Spectrum & 2D Tight-Binding Dispersion

Pure Python + NumPy + Matplotlib (ZERO LaTeX / TeXLive required).
Saves a crisp 1920x1080 Dark Cinema preview PNG by default.

Usage:
    python3 examples/05_hofstadter_butterfly_teaser.py
    python3 examples/05_hofstadter_butterfly_teaser.py --output custom.png --q-max 36
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap
import numpy as np


# ---------------------------------------------------------------------------
# Color Palette (Yibai Studio Dark Cinema Theme)
# ---------------------------------------------------------------------------
BG_FIG = "#050814"
BG_AX = "#0A1122"
GRID_COL = "#1E293B"
SPINE_COL = "#334155"
TEXT_MAIN = "#F8FAFC"
TEXT_MUTED = "#94A3B8"
CYAN = "#38BDF8"
VIOLET = "#A78BFA"
AMBER = "#FBBF24"
CORAL = "#FB7185"
EMERALD = "#34D399"


def configure_style() -> None:
    """Configure crisp TeX-free Computer Modern math typography."""
    plt.rcParams.update({
        "text.usetex": False,
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "mathtext.fontset": "cm",
        "figure.facecolor": BG_FIG,
        "axes.facecolor": BG_AX,
        "axes.edgecolor": SPINE_COL,
        "axes.linewidth": 1.0,
        "axes.labelcolor": TEXT_MAIN,
        "xtick.color": TEXT_MUTED,
        "ytick.color": TEXT_MUTED,
        "text.color": TEXT_MAIN,
        "grid.color": GRID_COL,
        "grid.linestyle": "--",
        "grid.linewidth": 0.65,
        "savefig.facecolor": BG_FIG,
        "savefig.edgecolor": "none",
    })


# ---------------------------------------------------------------------------
# Physics Engine: Exact Harper Matrix Spectrum & Magnetic Bloch Bands
# ---------------------------------------------------------------------------
def harper_eigenvalues(p: int, q: int, kx: float, ky: float) -> np.ndarray:
    """Return sorted eigenvalues of the q x q Hermitian Harper Hamiltonian.

    For rational flux alpha = p / q (hopping t = 1):
        H_{m,m}   = 2 cos(2*pi*m*p/q + ky)
        H_{m,m+1} = 1   (with Bloch phase exp(i*q*kx) at the periodic boundary)
    """
    if q == 1:
        return np.array([2.0 * (math.cos(kx) + math.cos(ky))], dtype=np.float64)

    m = np.arange(q, dtype=np.float64)
    mat = np.zeros((q, q), dtype=np.complex128)
    np.fill_diagonal(mat, 2.0 * np.cos(2.0 * np.pi * m * (p / q) + ky))

    for idx in range(q - 1):
        mat[idx, idx + 1] = 1.0
        mat[idx + 1, idx] = 1.0

    # Periodic magnetic Bloch boundary term
    phase = complex(math.cos(q * kx), math.sin(q * kx))
    if q == 2:
        mat[0, 1] += phase.conjugate()
        mat[1, 0] += phase
    else:
        mat[0, q - 1] += phase.conjugate()
        mat[q - 1, 0] += phase

    return np.linalg.eigvalsh(mat)


def compute_butterfly_segments(q_max: int = 36) -> tuple[np.ndarray, np.ndarray, int]:
    """Compute exact magnetic Bloch band intervals for all coprime p/q <= 1.

    By Chambers' relation, the extrema of each Harper band occur at the
    zone-center / zone-boundary corners (q*kx, q*ky) in {(0, 0), (pi, 0), (pi, pi)}.
    """
    segments: list[list[tuple[float, float]]] = []
    energies: list[float] = []
    n_flux = 0

    # Endpoints alpha = 0 and alpha = 1 span [-4, 4]
    for alpha_end in (0.0, 1.0):
        segments.append([(alpha_end, -4.0), (alpha_end, 4.0)])
        energies.append(0.0)
        n_flux += 1

    for q in range(2, q_max + 1):
        for p in range(1, q):
            if math.gcd(p, q) != 1:
                continue
            alpha = p / q
            n_flux += 1
            e_00 = harper_eigenvalues(p, q, 0.0, 0.0)
            e_pi = harper_eigenvalues(p, q, math.pi / q, math.pi / q)
            e_lo = np.minimum(e_00, e_pi)
            e_hi = np.maximum(e_00, e_pi)
            # Enforce subtle minimum height for crisp rasterization at high q
            mid = 0.5 * (e_lo + e_hi)
            half = np.maximum(0.5 * (e_hi - e_lo), 0.012)
            for m_val, h_val in zip(mid, half):
                segments.append([(alpha, float(m_val - h_val)), (alpha, float(m_val + h_val))])
                energies.append(float(abs(m_val)))

    return np.array(segments, dtype=np.float64), np.array(energies, dtype=np.float64), n_flux


def compute_q3_bloch_bands(n_k: int = 240) -> tuple[np.ndarray, np.ndarray]:
    """Compute the 3 magnetic Bloch sub-bands at flux alpha = 1/3."""
    kx = np.linspace(-np.pi, np.pi, n_k)
    bands = np.empty((n_k, 3), dtype=np.float64)
    for i, k in enumerate(kx):
        bands[i] = harper_eigenvalues(1, 3, float(k), 0.0)
    return kx, bands


# ---------------------------------------------------------------------------
# Figure Builder
# ---------------------------------------------------------------------------
def render_preview(output_path: Path, q_max: int = 36) -> None:
    configure_style()

    segments, energies, n_flux = compute_butterfly_segments(q_max=q_max)
    kx_band, bands_q3 = compute_q3_bloch_bands()

    # Exact 1920x1080 canvas (16 x 9 inches @ 120 dpi)
    fig = plt.figure(figsize=(16.0, 9.0), dpi=120)
    gs = gridspec.GridSpec(
        2, 2,
        figure=fig,
        width_ratios=[1.72, 1.0],
        height_ratios=[1.08, 1.0],
        wspace=0.20,
        hspace=0.33,
        left=0.058, right=0.968, top=0.835, bottom=0.108,
    )

    ax_bfly = fig.add_subplot(gs[:, 0])
    ax_bz = fig.add_subplot(gs[0, 1])
    ax_q3 = fig.add_subplot(gs[1, 1])

    # --- Header & Studio Badge ---
    fig.text(
        0.058, 0.940,
        "Hofstadter Butterfly Fractal Spectrum & Magnetic Bloch Bands",
        fontsize=21.0, fontweight="bold", color=TEXT_MAIN,
    )
    fig.text(
        0.058, 0.892,
        r"$H\psi_m = \psi_{m+1} + \psi_{m-1} + 2\cos(2\pi m\alpha + k_y)\psi_m = E\psi_m$"
        f"     |     Exact Hermitian Harper diag ($q \\leq {q_max}$, {n_flux} coprime fluxes)",
        fontsize=12.0, color=TEXT_MUTED,
    )
    fig.text(
        0.968, 0.940,
        "YIBAI STUDIO",
        fontsize=11.0, fontweight="bold", color=CYAN, ha="right",
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#0F2942", edgecolor=CYAN, linewidth=1.0),
    )
    fig.text(
        0.968, 0.892,
        "MIT Pure-Python Teaser  •  Zero TeXLive  •  1920×1080",
        fontsize=9.8, color=TEXT_MUTED, ha="right",
    )

    # --- Panel 1: Hofstadter Butterfly ---
    cmap_bfly = LinearSegmentedColormap.from_list(
        "yibai_butterfly",
        [CYAN, "#60A5FA", VIOLET, "#C084FC", AMBER],
    )
    norm_e = plt.Normalize(vmin=0.0, vmax=3.85)

    # Soft outer bloom pass + razor-sharp core pass
    lc_glow = LineCollection(
        segments, cmap=cmap_bfly, norm=norm_e,
        linewidths=2.8, alpha=0.14, zorder=2,
    )
    lc_glow.set_array(energies)
    ax_bfly.add_collection(lc_glow)

    lc_core = LineCollection(
        segments, cmap=cmap_bfly, norm=norm_e,
        linewidths=1.05, alpha=0.92, zorder=3,
    )
    lc_core.set_array(energies)
    ax_bfly.add_collection(lc_core)

    # Reference flux lines at alpha = 1/3 and alpha = 2/5
    ax_bfly.axvline(1.0 / 3.0, color=AMBER, linestyle="--", linewidth=1.1, alpha=0.70, zorder=4)
    ax_bfly.axvline(0.5, color=EMERALD, linestyle=":", linewidth=1.0, alpha=0.55, zorder=4)

    # Subtle landmark annotations placed strictly in open gap space
    ax_bfly.text(
        1.0 / 3.0, 3.92, r"$\alpha = 1/3$", color=AMBER, fontsize=10.5,
        ha="center", va="bottom", fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BG_FIG, edgecolor=AMBER, linewidth=0.8, alpha=0.9),
    )
    ax_bfly.text(
        0.5, 3.92, r"$\alpha = 1/2$", color=EMERALD, fontsize=10.0,
        ha="center", va="bottom",
        bbox=dict(boxstyle="round,pad=0.20", facecolor=BG_FIG, edgecolor=EMERALD, linewidth=0.7, alpha=0.85),
    )
    ax_bfly.annotate(
        "Van Hove\nsaddle ($E=0$)",
        xy=(0.015, 0.0), xytext=(0.115, 0.0),
        color=TEXT_MAIN, fontsize=9.2, ha="left", va="center",
        arrowprops=dict(arrowstyle="->", color=CYAN, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#0F1B33", edgecolor=CYAN, lw=0.7, alpha=0.92),
        zorder=6,
    )
    ax_bfly.text(
        0.23, -2.05, r"$C = -1$", color=CORAL, fontsize=9.5, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.18", facecolor=BG_FIG, edgecolor=CORAL, lw=0.6, alpha=0.85),
    )
    ax_bfly.text(
        0.77, 2.05, r"$C = +1$", color=EMERALD, fontsize=9.5, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.18", facecolor=BG_FIG, edgecolor=EMERALD, lw=0.6, alpha=0.85),
    )

    ax_bfly.set_xlim(-0.02, 1.02)
    ax_bfly.set_ylim(-4.35, 4.45)
    ax_bfly.set_title(
        r"Recursive Hofstadter Energy Spectrum  $E(\alpha = \Phi/\Phi_0)$",
        fontsize=13.5, fontweight="bold", pad=10, color=TEXT_MAIN,
    )
    ax_bfly.set_xlabel(r"Magnetic flux per plaquette  $\alpha = \Phi / \Phi_0 = p / q$", fontsize=11.5)
    ax_bfly.set_ylabel(r"Energy eigenvalue  $E / t$", fontsize=11.5)
    ax_bfly.grid(True, alpha=0.45)

    # --- Panel 2: 2D Square-Lattice Brillouin Zone Dispersion (alpha = 0) ---
    grid_k = np.linspace(-np.pi, np.pi, 260)
    KX, KY = np.meshgrid(grid_k, grid_k)
    E_bz = -2.0 * (np.cos(KX) + np.cos(KY))

    cmap_bz = LinearSegmentedColormap.from_list(
        "yibai_bz",
        ["#07142E", "#123463", "#0EA5E9", "#8B5CF6", "#F59E0B"],
    )
    im_bz = ax_bz.contourf(KX, KY, E_bz, levels=28, cmap=cmap_bz, alpha=0.92)
    ax_bz.contour(KX, KY, E_bz, levels=[-3.0, -2.0, -1.0, 1.0, 2.0, 3.0],
                  colors="#CBD5E1", linewidths=0.55, alpha=0.38)
    # Highlight Van Hove diamond Fermi contour E = 0
    ax_bz.contour(KX, KY, E_bz, levels=[0.0], colors=[AMBER], linewidths=2.0, zorder=4)

    # Symmetry points with high-contrast pill backing
    sym_pts = [
        (0.0, 0.0, r"$\Gamma$", 0.22, 0.22),
        (np.pi, 0.0, r"$X$", -0.58, 0.16),
        (np.pi, np.pi, r"$M$", -0.62, -0.55),
    ]
    for sx, sy, label, dx, dy in sym_pts:
        ax_bz.scatter([sx], [sy], s=36, color=TEXT_MAIN, edgecolor=BG_FIG, linewidth=0.9, zorder=6)
        ax_bz.text(
            sx + dx, sy + dy, label, color=TEXT_MAIN, fontsize=10.5, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", facecolor=BG_FIG, edgecolor=SPINE_COL, lw=0.6, alpha=0.82),
            zorder=7,
        )

    cbar = fig.colorbar(im_bz, ax=ax_bz, pad=0.025, fraction=0.05)
    cbar.ax.tick_params(labelsize=8.5, colors=TEXT_MUTED)
    cbar.outline.set_edgecolor(SPINE_COL)
    cbar.set_label(r"$E/t$", fontsize=10.0, color=TEXT_MAIN)

    ax_bz.set_xlim(-np.pi, np.pi)
    ax_bz.set_ylim(-np.pi, np.pi)
    ax_bz.set_xticks([-np.pi, 0.0, np.pi])
    ax_bz.set_xticklabels([r"$-\pi$", r"$0$", r"$\pi$"], fontsize=10.0)
    ax_bz.set_yticks([-np.pi, 0.0, np.pi])
    ax_bz.set_yticklabels([r"$-\pi$", r"$0$", r"$\pi$"], fontsize=10.0)
    ax_bz.set_title(
        r"Tight-Binding Dispersion ($\alpha = 0$) & $E=0$ Saddle",
        fontsize=12.2, fontweight="bold", pad=9,
    )
    ax_bz.set_xlabel(r"$k_x a$", fontsize=10.5)
    ax_bz.set_ylabel(r"$k_y a$", fontsize=10.5)

    # --- Panel 3: Magnetic Bloch Sub-bands at alpha = 1/3 ---
    band_colors = [CYAN, VIOLET, AMBER]
    band_labels = [r"$E_1\ (C=-1)$", r"$E_2\ (C=+2)$", r"$E_3\ (C=-1)$"]
    for idx in range(3):
        col = band_colors[idx]
        ax_q3.plot(kx_band, bands_q3[:, idx], color=col, linewidth=4.8, alpha=0.18, zorder=2)
        ax_q3.plot(kx_band, bands_q3[:, idx], color=col, linewidth=2.1, label=band_labels[idx], zorder=3)

    # Shade the two topological gaps
    ax_q3.axhspan(float(bands_q3[:, 0].max()), float(bands_q3[:, 1].min()),
                  color=CORAL, alpha=0.11, zorder=1)
    ax_q3.axhspan(float(bands_q3[:, 1].max()), float(bands_q3[:, 2].min()),
                  color=EMERALD, alpha=0.11, zorder=1)
    ax_q3.text(0.0, -1.35, "Bulk Gap 1", color=CORAL, fontsize=8.8, ha="center", va="center", fontweight="bold")
    ax_q3.text(0.0, 1.35, "Bulk Gap 2", color=EMERALD, fontsize=8.8, ha="center", va="center", fontweight="bold")

    ax_q3.set_xlim(-np.pi, np.pi)
    ax_q3.set_ylim(-3.15, 3.85)
    ax_q3.set_xticks([-np.pi, -np.pi / 3, np.pi / 3, np.pi])
    ax_q3.set_xticklabels([r"$-\pi$", r"$-\pi/3$", r"$\pi/3$", r"$\pi$"], fontsize=9.8)
    ax_q3.set_title(
        r"Magnetic Bloch Slice at $\alpha = 1/3$ ($k_y = 0$, $\Sigma C_n = 0$)",
        fontsize=12.2, fontweight="bold", pad=9,
    )
    ax_q3.set_xlabel(r"Crystal momentum  $k_x a$  (period $2\pi/3$)", fontsize=10.5)
    ax_q3.set_ylabel(r"Energy  $E / t$", fontsize=10.5)
    ax_q3.grid(True, alpha=0.45)
    ax_q3.legend(
        loc="upper center", fontsize=8.8, frameon=True,
        facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.94, ncol=3,
        handlelength=1.4, columnspacing=1.0,
    )

    # --- Footer Telemetry Strip ---
    fig.text(
        0.058, 0.032,
        "Live 60fps Lab: /lab?model=hofstadter   |   Pack 01 (5 Scenes + Colab): yibai4.gumroad.com/l/zndgil",
        fontsize=9.4, color=TEXT_MUTED,
    )
    fig.text(
        0.968, 0.032,
        "Yibai Studio  •  github.com/yibai2175-ai/python-stem-physics-animations",
        fontsize=9.4, color=CYAN, ha="right",
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=120, facecolor=BG_FIG)
    plt.close(fig)


def main() -> None:
    default_out = Path(__file__).resolve().parent.parent / "assets" / "hofstadter_butterfly_preview.png"
    parser = argparse.ArgumentParser(description="Render 1920x1080 Hofstadter Butterfly teaser PNG.")
    parser.add_argument("--output", type=Path, default=default_out, help="Output PNG path.")
    parser.add_argument("--q-max", type=int, default=36, help="Maximum denominator q for rational flux p/q.")
    args = parser.parse_args()

    render_preview(args.output, q_max=args.q_max)
    print(f"Saved Hofstadter Butterfly preview -> {args.output}")


if __name__ == "__main__":
    main()
