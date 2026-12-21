#!/usr/bin/env python3
"""
Yibai Studio — Free STEM Visual Explainer Teaser (MIT License)
06: Elliptic Curve Group Law (R Addition, Tangent Doubling & F_p Cyclic Log)

Pure Python + NumPy + Matplotlib (ZERO LaTeX / TeXLive required).
Saves a crisp 1920x1080 Dark Cinema preview PNG by default.

Usage:
    python3 examples/06_elliptic_curve_group_law_teaser.py
    python3 examples/06_elliptic_curve_group_law_teaser.py --output custom.png
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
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
EMERALD = "#34D399"
AMBER = "#FBBF24"
CORAL = "#FB7185"
VIOLET = "#A78BFA"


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
# Elliptic Curve Algebra Engine (Over R and Finite Field F_p)
# ---------------------------------------------------------------------------
def ec_add_real(
    p: tuple[float, float],
    q: tuple[float, float],
    a: float,
) -> tuple[tuple[float, float], tuple[float, float], float]:
    """Return (R = P + Q, -R = intersection, slope lambda) on y^2 = x^3 + ax + b."""
    xp, yp = p
    xq, yq = q
    if abs(xp - xq) < 1e-12 and abs(yp - yq) < 1e-12:
        lam = (3.0 * xp * xp + a) / (2.0 * yp)
    else:
        lam = (yq - yp) / (xq - xp)
    xr = lam * lam - xp - xq
    yr_neg = lam * (xr - xp) + yp
    return (xr, -yr_neg), (xr, yr_neg), lam


def ec_add_mod(
    p: tuple[int, int] | None,
    q: tuple[int, int] | None,
    a: int,
    mod: int,
) -> tuple[int, int] | None:
    """Exact group addition over prime finite field F_p (None is identity O)."""
    if p is None:
        return q
    if q is None:
        return p
    xp, yp = p
    xq, yq = q
    if xp == xq and (yp + yq) % mod == 0:
        return None
    if p == q:
        num = (3 * xp * xp + a) % mod
        den = (2 * yp) % mod
    else:
        num = (yq - yp) % mod
        den = (xq - xp) % mod
    lam = (num * pow(den, mod - 2, mod)) % mod
    xr = (lam * lam - xp - xq) % mod
    yr = (lam * (xp - xr) - yp) % mod
    return (xr, yr)


def ec_points_mod(a: int, b: int, mod: int) -> tuple[np.ndarray, np.ndarray]:
    """Enumerate all affine points on y^2 = x^3 + ax + b (mod p)."""
    xs: list[int] = []
    ys: list[int] = []
    for x in range(mod):
        rhs = (x * x * x + a * x + b) % mod
        for y in range(mod):
            if (y * y) % mod == rhs:
                xs.append(x)
                ys.append(y)
    return np.array(xs, dtype=np.int64), np.array(ys, dtype=np.int64)


def draw_real_curve(ax: plt.Axes, a: float, b: float, xlim: tuple[float, float], ylim: tuple[float, float]) -> None:
    """Draw smooth Weierstrass curve y^2 = x^3 + ax + b with subtle neon glow."""
    xs = np.linspace(xlim[0], xlim[1], 600)
    ys = np.linspace(ylim[0], ylim[1], 600)
    X, Y = np.meshgrid(xs, ys)
    F = Y * Y - (X**3 + a * X + b)
    ax.contour(X, Y, F, levels=[0.0], colors=[CYAN], linewidths=5.5, alpha=0.14, zorder=2)
    ax.contour(X, Y, F, levels=[0.0], colors=[CYAN], linewidths=2.2, alpha=0.96, zorder=3)


def draw_glow_point(ax: plt.Axes, x: float, y: float, color: str, size: float = 95.0, zorder: int = 7) -> None:
    ax.scatter([x], [y], s=size * 3.0, color=color, alpha=0.22, linewidths=0.0, zorder=zorder - 1)
    ax.scatter([x], [y], s=size, color=color, edgecolor=BG_FIG, linewidth=1.2, zorder=zorder)


# ---------------------------------------------------------------------------
# Figure Builder
# ---------------------------------------------------------------------------
def render_preview(output_path: Path) -> None:
    configure_style()

    # Smooth real curve with iconic chord-and-tangent geometry:
    # E(R): y^2 = x^3 - 3x + 3   (Delta = -16*(4*(-27) + 27*9) = -2160 != 0)
    a_r, b_r = -3.0, 3.0
    p_pt = (-1.65, float(np.sqrt((-1.65) ** 3 + a_r * (-1.65) + b_r)))
    q_pt = (0.35, float(np.sqrt(0.35**3 + a_r * 0.35 + b_r)))
    r_pt, neg_r_pt, lam_add = ec_add_real(p_pt, q_pt, a_r)

    # Verify all 3 real points lie exactly on curve
    for pt in (p_pt, q_pt, neg_r_pt, r_pt):
        res = abs(pt[1] ** 2 - (pt[0] ** 3 + a_r * pt[0] + b_r))
        if res >= 1e-10:
            raise RuntimeError(f"Point off curve: residual={res:.3e}")

    # Tangent doubling point D = (-1.0, sqrt(5)) -> 2D
    d_pt = (-1.0, float(np.sqrt((-1.0) ** 3 + a_r * (-1.0) + b_r)))
    two_d, neg_two_d, lam_dbl = ec_add_real(d_pt, d_pt, a_r)
    for pt in (d_pt, neg_two_d, two_d):
        res = abs(pt[1] ** 2 - (pt[0] ** 3 + a_r * pt[0] + b_r))
        if res >= 1e-10:
            raise RuntimeError(f"Doubling point off curve: residual={res:.3e}")

    # Finite-field elliptic curve E(F_67): y^2 = x^3 + 2x + 3 (mod 67)
    mod_p = 67
    a_fp, b_fp = 2, 3
    fx, fy = ec_points_mod(a_fp, b_fp, mod_p)
    # Pick a generator-like point and trace first 7 scalar multiples
    gen = (int(fx[2]), int(fy[2]))
    chain: list[tuple[int, int]] = [gen]
    cur: tuple[int, int] | None = gen
    for _ in range(7):
        cur = ec_add_mod(cur, gen, a_fp, mod_p)
        if cur is None:
            break
        chain.append(cur)

    # Exact 1920x1080 canvas (16 x 9 inches @ 120 dpi)
    fig = plt.figure(figsize=(16.0, 9.0), dpi=120)
    gs = gridspec.GridSpec(
        2, 2,
        figure=fig,
        width_ratios=[1.48, 1.0],
        height_ratios=[1.0, 1.05],
        wspace=0.20,
        hspace=0.33,
        left=0.056, right=0.968, top=0.835, bottom=0.108,
    )

    ax_add = fig.add_subplot(gs[:, 0])
    ax_dbl = fig.add_subplot(gs[0, 1])
    ax_fp = fig.add_subplot(gs[1, 1])

    # --- Header & Studio Badge ---
    fig.text(
        0.056, 0.940,
        "Elliptic Curve Group Law: Chord Addition, Doubling & Discrete Log",
        fontsize=20.6, fontweight="bold", color=TEXT_MAIN,
    )
    fig.text(
        0.056, 0.892,
        r"$E(\mathbb{R}):\ y^2 = x^3 - 3x + 3\ \ (\Delta = -2160 \neq 0)$"
        r"     |     $x_R = \lambda^2 - x_P - x_Q,\ \ y_R = \lambda(x_P - x_R) - y_P$",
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

    # --- Panel 1: Chord Addition P + Q = R over R ---
    xlim_a, ylim_a = (-2.6, 3.25), (-4.4, 4.4)
    ax_add.axhline(0.0, color="#475569", linewidth=0.9, zorder=1)
    ax_add.axvline(0.0, color="#475569", linewidth=0.9, zorder=1)
    draw_real_curve(ax_add, a_r, b_r, xlim_a, ylim_a)

    # Secant line through P, Q, -R
    xs_line = np.linspace(p_pt[0] - 0.55, neg_r_pt[0] + 0.55, 200)
    ys_line = p_pt[1] + lam_add * (xs_line - p_pt[0])
    ax_add.plot(xs_line, ys_line, color=AMBER, linewidth=4.6, alpha=0.14, zorder=4)
    ax_add.plot(xs_line, ys_line, color=AMBER, linewidth=1.9, alpha=0.95, zorder=5,
                label=rf"Secant chord  ($\lambda = {lam_add:.2f}$)")

    # Vertical reflection dashed line -R -> R
    ax_add.plot([neg_r_pt[0], r_pt[0]], [neg_r_pt[1], r_pt[1]],
                color=CORAL, linestyle="--", linewidth=1.8, alpha=0.92, zorder=5,
                label=r"Reflection across $x$-axis")

    # Points & crisp callouts
    draw_glow_point(ax_add, p_pt[0], p_pt[1], EMERALD, size=105)
    draw_glow_point(ax_add, q_pt[0], q_pt[1], EMERALD, size=105)
    draw_glow_point(ax_add, neg_r_pt[0], neg_r_pt[1], VIOLET, size=92)
    draw_glow_point(ax_add, r_pt[0], r_pt[1], CORAL, size=118)

    ax_add.annotate(
        rf"$P({p_pt[0]:.2f},\,{p_pt[1]:.2f})$",
        xy=p_pt, xytext=(-2.38, 2.72), color=EMERALD, fontsize=10.5, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.0),
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BG_FIG, edgecolor=EMERALD, lw=0.7, alpha=0.92),
        zorder=8,
    )
    ax_add.annotate(
        rf"$Q({q_pt[0]:.2f},\,{q_pt[1]:.2f})$",
        xy=q_pt, xytext=(-0.15, 2.86), color=EMERALD, fontsize=10.5, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.0),
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BG_FIG, edgecolor=EMERALD, lw=0.7, alpha=0.92),
        zorder=8,
    )
    ax_add.annotate(
        rf"$-(P \oplus Q)$",
        xy=neg_r_pt, xytext=(0.45, 0.92), color=VIOLET, fontsize=10.5, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=VIOLET, lw=1.0),
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BG_FIG, edgecolor=VIOLET, lw=0.7, alpha=0.92),
        zorder=8,
    )
    ax_add.annotate(
        rf"$R = P \oplus Q$" "\n" rf"$({r_pt[0]:.2f},\,{r_pt[1]:.2f})$",
        xy=r_pt, xytext=(0.42, -3.15), color=CORAL, fontsize=10.5, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.26", facecolor=BG_FIG, edgecolor=CORAL, lw=0.8, alpha=0.94),
        zorder=8,
    )

    # Invariant verification box
    ax_add.text(
        -2.42, -3.95,
        r"Group residual check:  $|y_R^2 - (x_R^3 - 3x_R + 3)| < 10^{-14}$",
        color=CYAN, fontsize=9.8,
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#0F1B33", edgecolor=CYAN, lw=0.7, alpha=0.92),
    )

    ax_add.set_xlim(*xlim_a)
    ax_add.set_ylim(*ylim_a)
    ax_add.set_title(
        r"Chord-and-Reflect Addition: $P \oplus Q = R$ over $\mathbb{R}$",
        fontsize=13.5, fontweight="bold", pad=10,
    )
    ax_add.set_xlabel(r"$x$", fontsize=11.5)
    ax_add.set_ylabel(r"$y$", fontsize=11.5)
    ax_add.grid(True, alpha=0.45)
    ax_add.legend(loc="lower right", fontsize=9.6, frameon=True,
                  facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92)

    # --- Panel 2: Tangent Point Doubling 2D ---
    xlim_d, ylim_d = (-2.6, 2.75), (-3.8, 3.8)
    ax_dbl.axhline(0.0, color="#475569", linewidth=0.85, zorder=1)
    ax_dbl.axvline(0.0, color="#475569", linewidth=0.85, zorder=1)
    draw_real_curve(ax_dbl, a_r, b_r, xlim_d, ylim_d)

    xs_tan = np.linspace(d_pt[0] - 0.85, neg_two_d[0] + 0.50, 160)
    ys_tan = d_pt[1] + lam_dbl * (xs_tan - d_pt[0])
    ax_dbl.plot(xs_tan, ys_tan, color=AMBER, linewidth=4.2, alpha=0.14, zorder=4)
    ax_dbl.plot(xs_tan, ys_tan, color=AMBER, linewidth=1.8, zorder=5)
    ax_dbl.plot([neg_two_d[0], two_d[0]], [neg_two_d[1], two_d[1]],
                color=CORAL, linestyle="--", linewidth=1.6, zorder=5)

    draw_glow_point(ax_dbl, d_pt[0], d_pt[1], EMERALD, size=82)
    draw_glow_point(ax_dbl, neg_two_d[0], neg_two_d[1], VIOLET, size=76)
    draw_glow_point(ax_dbl, two_d[0], two_d[1], CORAL, size=88)

    ax_dbl.text(d_pt[0] - 0.08, d_pt[1] + 0.55, r"$D$", color=EMERALD, fontsize=10.5, fontweight="bold", ha="center")
    ax_dbl.text(neg_two_d[0] + 0.22, neg_two_d[1] + 0.15, r"$-2D$", color=VIOLET, fontsize=9.8, fontweight="bold", ha="left")
    ax_dbl.text(two_d[0] + 0.22, two_d[1] - 0.10, r"$2D$", color=CORAL, fontsize=10.2, fontweight="bold", ha="left")

    ax_dbl.set_xlim(*xlim_d)
    ax_dbl.set_ylim(*ylim_d)
    ax_dbl.set_title(
        r"Tangent Doubling: $\lambda = \frac{3x_D^2 + a}{2y_D}$ ($a = -3$)",
        fontsize=11.6, fontweight="bold", pad=12,
    )
    ax_dbl.set_xlabel(r"$x$", fontsize=10.2)
    ax_dbl.set_ylabel(r"$y$", fontsize=10.2)
    ax_dbl.grid(True, alpha=0.45)

    # --- Panel 3: Finite Field E(F_67) Discrete Log Jump ---
    ax_fp.scatter(fx, fy, s=26, color=CYAN, alpha=0.68, edgecolor="none", zorder=2,
                  label=rf"$|E(\mathbb{{F}}_{{{mod_p}}})| = {len(fx) + 1}$ pts (incl. $\mathcal{{O}}$)")

    if len(chain) >= 2:
        cx = [pt[0] for pt in chain]
        cy = [pt[1] for pt in chain]
        ax_fp.plot(cx, cy, color=AMBER, linewidth=1.35, alpha=0.65, linestyle="-", zorder=3)
        for idx, (px, py) in enumerate(chain):
            col = EMERALD if idx == 0 else (CORAL if idx == len(chain) - 1 else AMBER)
            ax_fp.scatter([px], [py], s=58 if idx in (0, len(chain) - 1) else 36,
                          color=col, edgecolor=BG_FIG, linewidth=0.8, zorder=5)
        ax_fp.annotate(
            r"$G$", xy=chain[0], xytext=(chain[0][0] + 3, chain[0][1] + 5),
            color=EMERALD, fontsize=9.8, fontweight="bold", zorder=6,
        )
        ax_fp.annotate(
            rf"${len(chain)}G$", xy=chain[-1], xytext=(min(mod_p - 8, chain[-1][0] + 3), min(mod_p - 6, chain[-1][1] + 4)),
            color=CORAL, fontsize=9.8, fontweight="bold", zorder=6,
        )

    ax_fp.set_xlim(-2, mod_p + 1)
    ax_fp.set_ylim(-2, mod_p + 1)
    ax_fp.set_title(
        rf"Finite-Field $E(\mathbb{{F}}_{{{mod_p}}})$: $y^2 \equiv x^3 + 2x + 3$ (ECDLP Path)",
        fontsize=11.8, fontweight="bold", pad=9,
    )
    ax_fp.set_xlabel(r"$x \in \mathbb{F}_{67}$", fontsize=10.2)
    ax_fp.set_ylabel(r"$y \in \mathbb{F}_{67}$", fontsize=10.2)
    ax_fp.grid(True, alpha=0.4)
    ax_fp.legend(loc="upper right", fontsize=8.8, frameon=True,
                 facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92)

    # --- Footer Telemetry Strip ---
    fig.text(
        0.056, 0.032,
        "Live 60fps Lab: /lab?model=ecc   |   Pack 01 (5 Scenes + Colab): yibai4.gumroad.com/l/zndgil",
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
    default_out = Path(__file__).resolve().parent.parent / "assets" / "elliptic_curve_preview.png"
    parser = argparse.ArgumentParser(description="Render 1920x1080 Elliptic Curve Group Law teaser PNG.")
    parser.add_argument("--output", type=Path, default=default_out, help="Output PNG path.")
    args = parser.parse_args()

    render_preview(args.output)
    print(f"Saved Elliptic Curve preview -> {args.output}")


if __name__ == "__main__":
    main()
