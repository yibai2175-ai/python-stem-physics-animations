#!/usr/bin/env python3
"""
Yibai Studio — Free STEM Visual Explainer Teaser (MIT License)
Double Pendulum Chaos: Twin RK4 Trajectories, Energy Drift & Lyapunov Divergence

Pure Python + NumPy + Matplotlib (ZERO LaTeX / TeXLive required).
Saves a crisp 1920x1080 Dark Cinema preview PNG by default.

Usage:
    python3 -W error::RuntimeWarning examples/double_pendulum_chaos.py
    python3 -W error::RuntimeWarning examples/double_pendulum_chaos.py --output custom.png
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
# Physics Engine: Exact Lagrangian Double Pendulum + RK4 Integrator
# ---------------------------------------------------------------------------
G = 9.81
M1 = 1.0
M2 = 1.0
L1 = 1.0
L2 = 1.0


def derivatives(state: np.ndarray) -> np.ndarray:
    """Return time derivatives [dtheta1, dtheta2, domega1, domega2]."""
    th1, th2, w1, w2 = float(state[0]), float(state[1]), float(state[2]), float(state[3])
    delta = th1 - th2
    sin_d = math.sin(delta)
    cos_d = math.cos(delta)

    denom = 2.0 * M1 + M2 - M2 * math.cos(2.0 * delta)
    dw1 = (
        -G * (2.0 * M1 + M2) * math.sin(th1)
        - M2 * G * math.sin(th1 - 2.0 * th2)
        - 2.0 * sin_d * M2 * (w2 * w2 * L2 + w1 * w1 * L1 * cos_d)
    ) / (L1 * denom)

    dw2 = (
        2.0 * sin_d * (
            w1 * w1 * L1 * (M1 + M2)
            + G * (M1 + M2) * math.cos(th1)
            + w2 * w2 * L2 * M2 * cos_d
        )
    ) / (L2 * denom)

    return np.array([w1, w2, dw1, dw2], dtype=np.float64)


def total_energy(states: np.ndarray) -> np.ndarray:
    """Compute exact mechanical energy E = T + V for an array of states (N, 4)."""
    th1, th2, w1, w2 = states[:, 0], states[:, 1], states[:, 2], states[:, 3]
    kinetic = (
        0.5 * (M1 + M2) * L1 * L1 * w1 * w1
        + 0.5 * M2 * L2 * L2 * w2 * w2
        + M2 * L1 * L2 * w1 * w2 * np.cos(th1 - th2)
    )
    potential = -(M1 + M2) * G * L1 * np.cos(th1) - M2 * G * L2 * np.cos(th2)
    return kinetic + potential


def integrate_rk4(state0: np.ndarray, t_max: float, dt: float) -> tuple[np.ndarray, np.ndarray]:
    """Integrate the double pendulum with fixed-step classical RK4."""
    n_steps = int(round(t_max / dt))
    t = np.linspace(0.0, n_steps * dt, n_steps + 1, dtype=np.float64)
    states = np.empty((n_steps + 1, 4), dtype=np.float64)
    states[0] = state0

    y = state0.copy()
    for i in range(n_steps):
        k1 = derivatives(y)
        k2 = derivatives(y + 0.5 * dt * k1)
        k3 = derivatives(y + 0.5 * dt * k2)
        k4 = derivatives(y + dt * k3)
        y = y + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        states[i + 1] = y

    return t, states


def cartesian_positions(states: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Convert generalized angles to Cartesian coordinates (x1, y1, x2, y2)."""
    th1, th2 = states[:, 0], states[:, 1]
    x1 = L1 * np.sin(th1)
    y1 = -L1 * np.cos(th1)
    x2 = x1 + L2 * np.sin(th2)
    y2 = y1 - L2 * np.cos(th2)
    return x1, y1, x2, y2


def fading_trail(
    ax: plt.Axes,
    x: np.ndarray,
    y: np.ndarray,
    color_hex: str,
    lw: float = 1.65,
    max_alpha: float = 0.90,
    min_alpha: float = 0.08,
    zorder: int = 3,
) -> None:
    """Plot a trajectory with smooth alpha fade toward earlier times."""
    pts = np.column_stack([x, y]).reshape(-1, 1, 2)
    segs = np.concatenate([pts[:-1], pts[1:]], axis=1)
    rgb = matplotlib.colors.to_rgb(color_hex)
    alphas = np.linspace(min_alpha, max_alpha, len(segs))
    rgba = np.zeros((len(segs), 4), dtype=np.float64)
    rgba[:, :3] = rgb
    rgba[:, 3] = alphas
    lc = LineCollection(segs, colors=rgba, linewidths=lw, capstyle="round", zorder=zorder)
    ax.add_collection(lc)


def render_preview(output_path: Path, t_max: float = 16.0, dt: float = 0.002, dtheta0: float = 1e-4) -> dict[str, float]:
    """Run twin RK4 integration and render crisp 1920x1080 Dark Cinema PNG."""
    configure_style()

    th1_0 = math.radians(122.0)
    th2_0 = math.radians(120.0)
    s0_a = np.array([th1_0, th2_0, 0.0, 0.0], dtype=np.float64)
    s0_b = np.array([th1_0 + dtheta0, th2_0, 0.0, 0.0], dtype=np.float64)

    t, sa = integrate_rk4(s0_a, t_max=t_max, dt=dt)
    _, sb = integrate_rk4(s0_b, t_max=t_max, dt=dt)

    ea = total_energy(sa)
    eb = total_energy(sb)
    e0_a = float(ea[0])
    e0_b = float(eb[0])
    drift_a = np.abs((ea - e0_a) / e0_a)
    drift_b = np.abs((eb - e0_b) / e0_b)

    # Full phase-space Euclidean separation
    diff = sb - sa
    sep = np.linalg.norm(diff, axis=1)
    sep0 = float(sep[0])
    log_ratio = np.log10(np.maximum(sep / sep0, 1.0))
    ln_ratio = np.log(np.maximum(sep / sep0, 1.0))

    # Estimate finite-time Lyapunov exponent over clean exponential growth regime
    fit_mask = (t >= 1.5) & (t <= 9.0) & (sep > 1.5 * sep0) & (sep < 1.2)
    if np.count_nonzero(fit_mask) < 50:
        fit_mask = (t >= 1.0) & (t <= 10.0)
    t_fit = t[fit_mask]
    slope_ln, intercept_ln = np.polyfit(t_fit, ln_ratio[fit_mask], 1)
    lam_est = float(slope_ln)

    # Cartesian trajectories for bob 2
    x1a, y1a, x2a, y2a = cartesian_positions(sa)
    x1b, y1b, x2b, y2b = cartesian_positions(sb)

    # Choose visually dramatic snapshot after clear macroscopic divergence
    snap_idx = int(np.searchsorted(t, 12.2))
    snap_idx = min(snap_idx, len(t) - 1)
    t_snap = float(t[snap_idx])

    # Downsample trajectory points cleanly for sharp rendering
    stride = max(1, len(t[:snap_idx + 1]) // 1800)

    # --- Figure & Layout (1920x1080 exact) ---
    fig = plt.figure(figsize=(16, 9), dpi=120, facecolor=BG_FIG)
    gs = gridspec.GridSpec(
        2, 2,
        width_ratios=[1.22, 1.05],
        height_ratios=[1.05, 0.95],
        left=0.055, right=0.968,
        top=0.845, bottom=0.105,
        wspace=0.22, hspace=0.34,
    )
    ax_traj = fig.add_subplot(gs[:, 0])
    ax_lyap = fig.add_subplot(gs[0, 1])
    ax_ener = fig.add_subplot(gs[1, 1])

    # --- Header Banner ---
    fig.text(
        0.055, 0.940,
        "Double Pendulum Chaos  —  Twin RK4, Energy Drift & Lyapunov",
        fontsize=18.8, fontweight="bold", color=TEXT_MAIN,
    )
    fig.text(
        0.055, 0.900,
        r"Equal masses $m_1=m_2=1\,\mathrm{kg}$, $l_1=l_2=1\,\mathrm{m}$, $\theta_1(0)=122^\circ$, "
        r"$\theta_2(0)=120^\circ$, $\Delta\theta_0=10^{-4}\,\mathrm{rad}$, classical RK4 ($\Delta t = 0.002\,\mathrm{s}$)",
        fontsize=11.6, color=TEXT_MUTED,
    )
    fig.text(
        0.968, 0.942,
        "PURE PYTHON  •  ZERO TeXLive",
        fontsize=9.6, fontweight="bold", color=CYAN, ha="right",
        bbox=dict(boxstyle="round,pad=0.34", facecolor="#0C1B33", edgecolor=CYAN, lw=0.9),
    )

    # --- Panel 1: Twin Real-Space Trajectories ---
    ax_traj.set_aspect("equal", adjustable="box")
    # Subtle radial reach ring (L1 + L2 = 2.0 m)
    theta_ring = np.linspace(0.0, 2.0 * np.pi, 360)
    ax_traj.plot(2.0 * np.cos(theta_ring), 2.0 * np.sin(theta_ring),
                 color="#1E293B", linestyle=":", linewidth=1.1, zorder=1)

    fading_trail(ax_traj, x2a[:snap_idx + 1:stride], y2a[:snap_idx + 1:stride],
                 CYAN, lw=1.7, max_alpha=0.88, min_alpha=0.06, zorder=3)
    fading_trail(ax_traj, x2b[:snap_idx + 1:stride], y2b[:snap_idx + 1:stride],
                 CORAL, lw=1.6, max_alpha=0.88, min_alpha=0.06, zorder=4)

    # Draw twin pendulum arms at t = t_snap
    for (x1, y1, x2, y2, col, lbl) in [
        (x1a[snap_idx], y1a[snap_idx], x2a[snap_idx], y2a[snap_idx], CYAN, r"Trajectory A ($\theta_1=122^\circ$)"),
        (x1b[snap_idx], y1b[snap_idx], x2b[snap_idx], y2b[snap_idx], CORAL, r"Trajectory B ($+\,10^{-4}\,\mathrm{rad}$)"),
    ]:
        ax_traj.plot([0.0, x1, x2], [0.0, y1, y2], color=col, linewidth=5.2, alpha=0.18, zorder=5)
        ax_traj.plot([0.0, x1, x2], [0.0, y1, y2], color=col, linewidth=2.4, zorder=6, label=lbl)
        ax_traj.scatter([x1], [y1], s=72, color=col, edgecolor=BG_FIG, linewidth=1.2, zorder=7)
        ax_traj.scatter([x2], [y2], s=105, color=col, edgecolor=TEXT_MAIN, linewidth=1.3, zorder=8)

    # Pivot & initial bob-2 marker
    ax_traj.scatter([0.0], [0.0], s=68, color=TEXT_MAIN, edgecolor=CYAN, linewidth=1.4, zorder=9)
    ax_traj.scatter([x2a[0]], [y2a[0]], s=54, marker="D", color=AMBER, edgecolor=BG_FIG,
                    linewidth=1.0, zorder=9, label=r"Start ($t=0\,\mathrm{s}$)")

    # Compact telemetry pill
    stats_text = (
        f"Snapshot  t = {t_snap:.1f} s\n"
        f"max |ΔE/E₀|  = {max(float(drift_a.max()), float(drift_b.max())):.2e}\n"
        f"Lyapunov λ₁  ≈ {lam_est:.2f} s⁻¹"
    )
    ax_traj.text(
        0.032, 0.035, stats_text,
        transform=ax_traj.transAxes, fontsize=9.8, color=TEXT_MAIN,
        family="monospace", va="bottom", ha="left",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#081020", edgecolor=SPINE_COL, lw=0.9, alpha=0.94),
        zorder=10,
    )

    ax_traj.set_xlim(-2.22, 2.22)
    ax_traj.set_ylim(-2.22, 2.22)
    ax_traj.set_title(
        rf"Twin Bob-2 Trajectories  $(x_2, y_2)$  up to $t = {t_snap:.1f}\,\mathrm{{s}}$",
        fontsize=13.2, fontweight="bold", pad=10,
    )
    ax_traj.set_xlabel(r"Horizontal position  $x$  (m)", fontsize=11.0)
    ax_traj.set_ylabel(r"Vertical position  $y$  (m)", fontsize=11.0)
    ax_traj.grid(True, alpha=0.45)
    ax_traj.legend(
        loc="upper center", fontsize=9.0, frameon=True,
        facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92,
        ncol=1, handlelength=1.8, borderpad=0.45,
        bbox_to_anchor=(0.5, 0.985),
    )

    # --- Panel 2: Lyapunov Divergence Curve ---
    t_sub = t[::5]
    ratio_sub = log_ratio[::5]

    ax_lyap.axvspan(float(t_fit[0]), float(t_fit[-1]), color=VIOLET, alpha=0.10, zorder=1,
                    label=r"Exponential fit window")
    ax_lyap.plot(t_sub, ratio_sub, color=AMBER, linewidth=4.6, alpha=0.16, zorder=2)
    ax_lyap.plot(t_sub, ratio_sub, color=AMBER, linewidth=2.0, zorder=3,
                 label=r"$\log_{10}(\|\Delta\mathbf{z}(t)\| / \|\Delta\mathbf{z}_0\|)$")

    fit_line_log10 = (intercept_ln + slope_ln * t_fit) / math.log(10.0)
    ax_lyap.plot(t_fit, fit_line_log10, color=EMERALD, linestyle="--", linewidth=2.1, zorder=4,
                 label=rf"Slope fit: $\lambda_1 \approx {lam_est:.2f}\,\mathrm{{s}}^{{-1}}$")

    # Mark snapshot time
    ax_lyap.axvline(t_snap, color=CORAL, linestyle=":", linewidth=1.35, alpha=0.85, zorder=2)
    ax_lyap.text(t_snap + 0.25, 0.35, rf"$t_{{\mathrm{{snap}}}} = {t_snap:.1f}\,\mathrm{{s}}$",
                 color=CORAL, fontsize=9.1, fontweight="bold", va="bottom")

    ax_lyap.set_xlim(0.0, t_max)
    y_top_lyap = max(5.6, float(log_ratio.max()) + 0.55)
    ax_lyap.set_ylim(-0.15, y_top_lyap)
    ax_lyap.set_title(
        r"Phase-Space Separation & Finite-Time Lyapunov Exponent",
        fontsize=12.8, fontweight="bold", pad=9,
    )
    ax_lyap.set_xlabel(r"Time  $t$  (s)", fontsize=10.8)
    ax_lyap.set_ylabel(r"$\log_{10}(\|\Delta\mathbf{z}(t)\| / \|\Delta\mathbf{z}_0\|)$", fontsize=10.6)
    ax_lyap.grid(True, alpha=0.45)
    ax_lyap.legend(
        loc="lower right", fontsize=8.9, frameon=True,
        facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92,
    )

    # --- Panel 3: Energy Drift |ΔE / E₀| ---
    floor_eps = 1e-16
    da_plot = np.maximum(drift_a[::10], floor_eps)
    db_plot = np.maximum(drift_b[::10], floor_eps)
    t_ener = t[::10]

    ax_ener.semilogy(t_ener, da_plot, color=CYAN, linewidth=1.45, alpha=0.90, label=r"Trajectory A $|\Delta E / E_0|$")
    ax_ener.semilogy(t_ener, db_plot, color=CORAL, linewidth=1.20, alpha=0.72, linestyle="--",
                     label=r"Trajectory B $|\Delta E / E_0|$")

    # Machine-epsilon reference & conservation ceiling
    peak_drift = max(float(drift_a.max()), float(drift_b.max()))
    ax_ener.axhline(peak_drift, color=EMERALD, linestyle=":", linewidth=1.2, alpha=0.85)
    ax_ener.text(
        0.025, 0.90,
        f"Peak drift: {peak_drift:.2e}  (E₀ = {e0_a:.3f} J)",
        transform=ax_ener.transAxes, fontsize=9.0, color=EMERALD, fontweight="bold",
        va="top", bbox=dict(boxstyle="round,pad=0.26", facecolor="#081020", edgecolor=EMERALD, lw=0.7, alpha=0.9),
    )

    ax_ener.set_xlim(0.0, t_max)
    ax_ener.set_ylim(1e-16, max(1e-5, peak_drift * 50.0))
    ax_ener.set_title(
        r"RK4 Energy Conservation Telemetry  $|\Delta E(t) / E_0|$",
        fontsize=12.8, fontweight="bold", pad=9,
    )
    ax_ener.set_xlabel(r"Time  $t$  (s)", fontsize=10.8)
    ax_ener.set_ylabel(r"Relative drift  $|\Delta E / E_0|$", fontsize=10.6)
    ax_ener.grid(True, which="major", alpha=0.45)
    ax_ener.legend(
        loc="lower right", fontsize=8.9, frameon=True,
        facecolor="#0F172A", edgecolor=SPINE_COL, framealpha=0.92,
    )

    # --- Footer Strip ---
    fig.text(
        0.055, 0.030,
        "Live 16-Model Lab v4.5: /lab?model=double_pendulum   |   Free Starter v3.0: yibai4.gumroad.com/l/adsbb",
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
        "e0": e0_a,
        "max_drift_a": float(drift_a.max()),
        "max_drift_b": float(drift_b.max()),
        "lyapunov_est": lam_est,
        "final_sep": float(sep[-1]),
    }


def main() -> None:
    default_out = (
        Path(__file__).resolve().parent.parent / "previews" / "double_pendulum_chaos_1920x1080.png"
    )
    parser = argparse.ArgumentParser(description="Render 1920x1080 Double Pendulum Chaos teaser PNG.")
    parser.add_argument("--output", type=Path, default=default_out, help="Output PNG path.")
    parser.add_argument("--t-max", type=float, default=16.0, help="Integration horizon in seconds.")
    parser.add_argument("--dt", type=float, default=0.002, help="RK4 fixed time step in seconds.")
    args = parser.parse_args()

    metrics = render_preview(args.output, t_max=args.t_max, dt=args.dt)
    print(
        f"Saved Double Pendulum preview -> {args.output} | "
        f"E0={metrics['e0']:.4f} J | "
        f"max|dE/E0|_A={metrics['max_drift_a']:.2e} | "
        f"max|dE/E0|_B={metrics['max_drift_b']:.2e} | "
        f"lambda1={metrics['lyapunov_est']:.3f} s^-1 | "
        f"final_sep={metrics['final_sep']:.3f}"
    )


if __name__ == "__main__":
    main()
