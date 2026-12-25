#!/usr/bin/env python3
"""
Yibai Studio — Free STEM Visual Explainer Teaser (MIT License)
Lorenz Strange Attractor: 3D Twin RK4 Butterfly Wings & Separation Curve

Pure Python + NumPy + Matplotlib (ZERO LaTeX / TeXLive required).
Saves a crisp 1920x1080 Dark Cinema preview PNG by default.

Usage:
    python3 -W error::RuntimeWarning examples/lorenz_strange_attractor.py
    python3 -W error::RuntimeWarning examples/lorenz_strange_attractor.py --output custom.png
"""

from __future__ import annotations

import argparse
import math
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
# Physics Engine: Lorenz '63 System + Classical RK4 Integrator
# ---------------------------------------------------------------------------
SIGMA = 10.0
RHO = 28.0
BETA = 8.0 / 3.0


def lorenz_rhs(state: np.ndarray) -> np.ndarray:
    """Return [dx/dt, dy/dt, dz/dt] for the Lorenz '63 system."""
    x, y, z = float(state[0]), float(state[1]), float(state[2])
    return np.array([
        SIGMA * (y - x),
        x * (RHO - z) - y,
        x * y - BETA * z,
    ], dtype=np.float64)


def integrate_rk4(state0: np.ndarray, t_max: float, dt: float) -> tuple[np.ndarray, np.ndarray]:
    """Integrate the Lorenz ODE system using fixed-step classical RK4."""
    n_steps = int(round(t_max / dt))
    t = np.linspace(0.0, n_steps * dt, n_steps + 1, dtype=np.float64)
    states = np.empty((n_steps + 1, 3), dtype=np.float64)
    states[0] = state0

    y = state0.copy()
    for i in range(n_steps):
        k1 = lorenz_rhs(y)
        k2 = lorenz_rhs(y + 0.5 * dt * k1)
        k3 = lorenz_rhs(y + 0.5 * dt * k2)
        k4 = lorenz_rhs(y + dt * k3)
        y = y + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        states[i + 1] = y

    return t, states


def render_preview(output_path: Path, t_max: float = 32.0, dt: float = 0.005, delta0: float = 1e-5) -> dict[str, float]:
    """Integrate twin Lorenz trajectories and save crisp 1920x1080 Dark Cinema PNG."""
    configure_style()

    s0_a = np.array([1.0, 1.0, 1.0], dtype=np.float64)
    s0_b = np.array([1.0 + delta0, 1.0, 1.0], dtype=np.float64)

    t, sa = integrate_rk4(s0_a, t_max=t_max, dt=dt)
    _, sb = integrate_rk4(s0_b, t_max=t_max, dt=dt)

    sep = np.linalg.norm(sb - sa, axis=1)
    safe_sep = np.maximum(sep, 1e-16)
    ln_sep = np.log(safe_sep)

    # Identify predictability horizon where ||Δr(t)|| first crosses 5.0
    cross_idx = int(np.argmax(sep >= 5.0)) if np.any(sep >= 5.0) else len(t) - 1
    t_horizon = float(t[cross_idx])

    # Estimate finite-time Lyapunov exponent over clean exponential ramp
    fit_mask = (t >= 2.0) & (t <= max(4.0, t_horizon - 1.5)) & (sep > 5.0 * delta0) & (sep < 1.5)
    t_fit = t[fit_mask]
    slope_ln, intercept_ln = np.polyfit(t_fit, ln_sep[fit_mask], 1)
    lam_est = float(slope_ln)

    # Equilibrium wing centers C+, C-
    c_xy = math.sqrt(BETA * (RHO - 1.0))
    c_z = RHO - 1.0

    # --- Figure & Layout (1920x1080 exact) ---
    fig = plt.figure(figsize=(16, 9), dpi=120, facecolor=BG_FIG)
    gs = gridspec.GridSpec(
        2, 2,
        width_ratios=[1.28, 1.0],
        height_ratios=[1.05, 0.95],
        left=0.025, right=0.968,
        top=0.845, bottom=0.105,
        wspace=0.16, hspace=0.34,
    )
    ax_3d = fig.add_subplot(gs[:, 0], projection="3d")
    ax_sep = fig.add_subplot(gs[0, 1])
    ax_xt = fig.add_subplot(gs[1, 1])

    # --- Header Banner ---
    fig.text(
        0.055, 0.940,
        "Lorenz Strange Attractor  —  3D Twin RK4 Wings & Butterfly Separation",
        fontsize=20.5, fontweight="bold", color=TEXT_MAIN,
    )
    fig.text(
        0.055, 0.900,
        r"$\sigma = 10$, $\rho = 28$, $\beta = 8/3$   |   "
        r"$\mathbf{r}_A(0)=(1,1,1)$, $\Delta x_0 = 10^{-5}$, classical RK4 ($\Delta t = 0.005$, $t \in [0, 32]$)",
        fontsize=11.6, color=TEXT_MUTED,
    )
    fig.text(
        0.968, 0.942,
        "PURE PYTHON  •  ZERO TeXLive",
        fontsize=9.6, fontweight="bold", color=CYAN, ha="right",
        bbox=dict(boxstyle="round,pad=0.34", facecolor="#0C1B33", edgecolor=CYAN, lw=0.9),
    )

    # --- Panel 1: 3D Twin RK4 Lorenz Butterfly ---
    ax_3d.set_facecolor(BG_FIG)
    for axis_obj in (ax_3d.xaxis, ax_3d.yaxis, ax_3d.zaxis):
        axis_obj.set_pane_color((0.039, 0.067, 0.133, 0.92))
        axis_obj.line.set_color(SPINE_COL)
        axis_obj._axinfo["grid"]["color"] = GRID_COL
        axis_obj._axinfo["grid"]["linewidth"] = 0.65

    # Soft glow + sharp trajectories
    ax_3d.plot(sa[:, 0], sa[:, 1], sa[:, 2], color=CYAN, linewidth=2.6, alpha=0.14, zorder=2)
    ax_3d.plot(sa[:, 0], sa[:, 1], sa[:, 2], color=CYAN, linewidth=1.05, alpha=0.92,
               label=r"Trajectory A: $(1, 1, 1)$", zorder=3)
    ax_3d.plot(sb[:, 0], sb[:, 1], sb[:, 2], color=CORAL, linewidth=2.4, alpha=0.12, zorder=2)
    ax_3d.plot(sb[:, 0], sb[:, 1], sb[:, 2], color=CORAL, linewidth=0.95, alpha=0.80,
               label=r"Trajectory B: $(1 + 10^{-5}, 1, 1)$", zorder=4)

    # Start, end markers & wing equilibria
    ax_3d.scatter([sa[0, 0]], [sa[0, 1]], [sa[0, 2]], s=55, color=EMERALD,
                  edgecolor=BG_FIG, linewidth=1.0, zorder=6, label=r"Start $t=0$")
    ax_3d.scatter([sa[-1, 0]], [sa[-1, 1]], [sa[-1, 2]], s=65, color=CYAN,
                  edgecolor=TEXT_MAIN, linewidth=1.0, zorder=7)
    ax_3d.scatter([sb[-1, 0]], [sb[-1, 1]], [sb[-1, 2]], s=65, color=CORAL,
                  edgecolor=TEXT_MAIN, linewidth=1.0, zorder=7)
    ax_3d.scatter([c_xy, -c_xy], [c_xy, -c_xy], [c_z, c_z], s=42, marker="x",
                  color=AMBER, linewidth=1.7, zorder=8, label=r"Equilibria $C_\pm$")

    ax_3d.view_init(elev=22, azim=-56)
    ax_3d.set_xlim(-22, 22)
    ax_3d.set_ylim(-28, 28)
    ax_3d.set_zlim(0, 52)
    ax_3d.set_xlabel("x", fontsize=11.0, labelpad=7, color=TEXT_MAIN)
    ax_3d.set_ylabel("y", fontsize=11.0, labelpad=7, color=TEXT_MAIN)
    ax_3d.set_zlabel("z", fontsize=11.0, labelpad=6, color=TEXT_MAIN)
    ax_3d.tick_params(labelsize=8.8, colors=TEXT_MUTED)
    ax_3d.set_title(
        r"3D Phase-Space Strange Attractor  $(x(t), y(t), z(t))$",
        fontsize=13.2, fontweight="bold", pad=2, color=TEXT_MAIN,
    )
    ax_3d.legend(
        loc="upper left", fontsize=8.8, frameon=True,
        facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92,
        bbox_to_anchor=(0.04, 0.96),
    )

    # Subtle telemetry badge inside figure coordinates beneath left 3D title
    fig.text(
        0.055, 0.130,
        f"||r_A(T) − r_B(T)|| = {float(sep[-1]):.2f}   |   "
        f"t_horizon (||Δr||=5) = {t_horizon:.2f}   |   "
        f"λ₁ ≈ {lam_est:.3f} (ref 0.906)",
        fontsize=9.2, family="monospace", color=TEXT_MAIN,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#081020", edgecolor=SPINE_COL, lw=0.85, alpha=0.94),
    )

    # --- Panel 2: Butterfly Separation Curve (semilogy) ---
    stride = 4
    ax_sep.semilogy(t[::stride], safe_sep[::stride], color=AMBER, linewidth=4.4, alpha=0.16, zorder=2)
    ax_sep.semilogy(t[::stride], safe_sep[::stride], color=AMBER, linewidth=1.9, zorder=3,
                    label=r"Measured $\|\Delta\mathbf{r}(t)\|$")

    fit_curve = np.exp(intercept_ln + slope_ln * t_fit)
    ax_sep.semilogy(t_fit, fit_curve, color=EMERALD, linestyle="--", linewidth=2.0, zorder=4,
                    label=rf"Fit: $\lambda_1 \approx {lam_est:.2f}$ (ref $0.906$)")

    ax_sep.axhline(5.0, color=VIOLET, linestyle=":", linewidth=1.2, alpha=0.8)
    ax_sep.axvline(t_horizon, color=CORAL, linestyle=":", linewidth=1.35, alpha=0.85)
    ax_sep.text(
        t_horizon + 0.35, 1.2e-4,
        rf"$t_{{\mathrm{{pred}}}} \approx {t_horizon:.1f}$",
        color=CORAL, fontsize=9.1, fontweight="bold", va="bottom",
    )
    ax_sep.text(
        0.5, 8.2,
        r"Macroscopic divergence ($\|\Delta\mathbf{r}\|=5$)",
        color=VIOLET, fontsize=8.4, fontweight="bold", va="bottom",
    )

    ax_sep.set_xlim(0.0, t_max)
    ax_sep.set_ylim(5e-6, 1.5e2)
    ax_sep.set_title(
        r"Exponential Butterfly Separation  $\|\mathbf{r}_A(t)-\mathbf{r}_B(t)\|$",
        fontsize=12.6, fontweight="bold", pad=9,
    )
    ax_sep.set_xlabel(r"Dimensionless time  $t$", fontsize=10.8)
    ax_sep.set_ylabel(r"Separation  $\|\Delta\mathbf{r}(t)\|$", fontsize=10.6)
    ax_sep.grid(True, which="major", alpha=0.45)
    ax_sep.legend(
        loc="lower right", fontsize=8.9, frameon=True,
        facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92,
    )

    # --- Panel 3: x(t) Wing-Switching Time Series ---
    ax_xt.plot(t[::stride], sa[::stride, 0], color=CYAN, linewidth=1.9, alpha=0.92,
               label=r"$x_A(t)$")
    ax_xt.plot(t[::stride], sb[::stride, 0], color=CORAL, linewidth=1.55, alpha=0.85,
               linestyle="--", label=r"$x_B(t)$ ($+\,10^{-5}$)")
    ax_xt.axvline(t_horizon, color=CORAL, linestyle=":", linewidth=1.35, alpha=0.85)
    ax_xt.axvspan(t_horizon, t_max, color=CORAL, alpha=0.07, zorder=0)
    ax_xt.text(
        t_max - 0.55, 20.6,
        "Diverged wings",
        color=CORAL, fontsize=8.6, fontweight="bold", va="top", ha="right",
    )

    ax_xt.set_xlim(0.0, t_max)
    ax_xt.set_ylim(-22.5, 22.5)
    ax_xt.set_title(
        r"Lobe-Switching Time Series  $x_A(t)$ vs. $x_B(t)$",
        fontsize=12.6, fontweight="bold", pad=9,
    )
    ax_xt.set_xlabel(r"Dimensionless time  $t$", fontsize=10.8)
    ax_xt.set_ylabel(r"Coordinate  $x(t)$", fontsize=10.6)
    ax_xt.grid(True, alpha=0.45)
    ax_xt.legend(
        loc="lower left", fontsize=8.9, frameon=True,
        facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92, ncol=2,
    )

    # --- Footer Strip ---
    fig.text(
        0.055, 0.030,
        "Live 24-Model Lab v6.5: /lab?model=lorenz_attractor   |   All-Access Bundle v5.0 (BUNDLE45): yibai4.gumroad.com/l/hrtmnw",
        fontsize=9.4, color=TEXT_MUTED,
    )
    fig.text(
        0.968, 0.030,
        "Yibai Studio  •  github.com/yibai2175-ai/python-stem-physics-animations",
        fontsize=9.4, color=CYAN, ha="right",
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=120, facecolor=BG_FIG)
    plt.close(fig)

    return {
        "delta0": float(sep[0]),
        "final_sep": float(sep[-1]),
        "max_sep": float(sep.max()),
        "t_horizon": t_horizon,
        "lyapunov_est": lam_est,
    }


def main() -> None:
    default_out = (
        Path(__file__).resolve().parent.parent / "previews" / "lorenz_strange_attractor_1920x1080.png"
    )
    parser = argparse.ArgumentParser(description="Render 1920x1080 Lorenz Strange Attractor teaser PNG.")
    parser.add_argument("--output", type=Path, default=default_out, help="Output PNG path.")
    parser.add_argument("--t-max", type=float, default=32.0, help="Integration horizon.")
    parser.add_argument("--dt", type=float, default=0.005, help="RK4 fixed time step.")
    args = parser.parse_args()

    metrics = render_preview(args.output, t_max=args.t_max, dt=args.dt)
    print(
        f"Saved Lorenz Strange Attractor preview -> {args.output} | "
        f"delta0={metrics['delta0']:.1e} | "
        f"t_horizon={metrics['t_horizon']:.2f} | "
        f"lambda1={metrics['lyapunov_est']:.3f} | "
        f"max_sep={metrics['max_sep']:.2f} | "
        f"final_sep={metrics['final_sep']:.2f}"
    )


if __name__ == "__main__":
    main()
