#!/usr/bin/env python3
"""
Yibai Studio — Free STEM Visual Explainer Sample
Damped Driven Duffing / Harmonic Phase-Space Portrait & Resonance Envelope

Pure Python + NumPy + Matplotlib + Pillow/FFmpeg (ZERO LaTeX/TeXLive required).

Usage:
    python3 teaser_harmonic_phase.py --preview
    python3 teaser_harmonic_phase.py
    python3 teaser_harmonic_phase.py --format gif --fps 18
    python3 teaser_harmonic_phase.py --format mp4 --output demo.mp4
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.collections import LineCollection
from matplotlib.animation import FuncAnimation, FFMpegWriter, PillowWriter
import numpy as np


# ---------------------------------------------------------------------------
# Color Palette (Yibai Studio Dark Scientific Theme)
# ---------------------------------------------------------------------------
BG_FIG = "#090E1A"
BG_AX = "#0F172A"
GRID_COL = "#1E293B"
TEXT_MAIN = "#F8FAFC"
TEXT_MUTED = "#94A3B8"
CYAN = "#38BDF8"       # Duffing nonlinear oscillator
EMERALD = "#34D399"    # Linear harmonic oscillator
AMBER = "#FBBF24"      # Backbone curve / markers
CORAL = "#FB7185"      # Unstable fold branch / jump event
INDIGO = "#818CF8"     # Potential / phase contours


def configure_style() -> None:
    """Configure crisp, TeX-free scientific typography."""
    plt.rcParams.update({
        "text.usetex": False,
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "mathtext.fontset": "dejavusans",
        "figure.facecolor": BG_FIG,
        "axes.facecolor": BG_AX,
        "axes.edgecolor": "#334155",
        "axes.linewidth": 1.0,
        "axes.labelcolor": TEXT_MAIN,
        "xtick.color": TEXT_MUTED,
        "ytick.color": TEXT_MUTED,
        "text.color": TEXT_MAIN,
        "grid.color": GRID_COL,
        "grid.linestyle": "--",
        "grid.linewidth": 0.7,
        "savefig.facecolor": BG_FIG,
        "savefig.edgecolor": "none",
    })


# ---------------------------------------------------------------------------
# Physics Engine: Pure NumPy RK4 Integrator + Analytical Resonance Curves
# ---------------------------------------------------------------------------
def simulate_chirp_rk4(
    omega0: float = 1.0,
    zeta: float = 0.045,
    beta: float = 0.35,
    f0: float = 0.35,
    w_start: float = 0.45,
    w_end: float = 2.05,
    t_total: float = 210.0,
    dt: float = 0.025,
) -> dict[str, np.ndarray]:
    """
    Integrate both the nonlinear Duffing oscillator and the linear harmonic
    reference under a slow upward frequency chirp using 4th-order Runge-Kutta.

    Equation of motion:
        x'' + 2*zeta*omega0*x' + omega0^2*x + beta*x^3 = F0 * cos(phi(t))
    where d(phi)/dt = omega(t) ensures true instantaneous driving frequency.
    """
    n_steps = int(round(t_total / dt)) + 1
    t = np.linspace(0.0, t_total, n_steps)
    chirp_rate = (w_end - w_start) / t_total

    def omega_of(tau: float) -> float:
        return w_start + chirp_rate * tau

    def phi_of(tau: float) -> float:
        return w_start * tau + 0.5 * chirp_rate * tau * tau

    # State: [x_duf, v_duf, x_lin, v_lin]
    # Initialize gently near quasi-static amplitude at w_start
    x0_init = f0 / (omega0**2 - w_start**2)
    y = np.array([x0_init, 0.0, x0_init, 0.0], dtype=np.float64)

    out = np.empty((n_steps, 4), dtype=np.float64)
    out[0] = y

    c_damp = 2.0 * zeta * omega0
    k_lin = omega0 * omega0

    def deriv(tau: float, s: np.ndarray) -> np.ndarray:
        xd, vd, xl, vl = s
        drive = f0 * np.cos(phi_of(tau))
        ad = drive - c_damp * vd - k_lin * xd - beta * (xd**3)
        al = drive - c_damp * vl - k_lin * xl
        return np.array([vd, ad, vl, al], dtype=np.float64)

    half_dt = 0.5 * dt
    sixth_dt = dt / 6.0
    for i in range(n_steps - 1):
        ti = t[i]
        k1 = deriv(ti, y)
        k2 = deriv(ti + half_dt, y + half_dt * k1)
        k3 = deriv(ti + half_dt, y + half_dt * k2)
        k4 = deriv(ti + dt, y + dt * k3)
        y = y + sixth_dt * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        out[i + 1] = y

    omega_t = w_start + chirp_rate * t
    phi_t = w_start * t + 0.5 * chirp_rate * t * t

    # Instantaneous Hilbert-like phase-space radius / oscillation envelope:
    # A_inst = sqrt(x^2 + (v / omega)^2), smoothed slightly over half-cycle
    env_duf_raw = np.sqrt(out[:, 0] ** 2 + (out[:, 1] / omega_t) ** 2)
    env_lin_raw = np.sqrt(out[:, 2] ** 2 + (out[:, 3] / omega_t) ** 2)

    win = max(5, int(round(3.2 / dt)))
    kernel = np.hanning(win)
    kernel /= kernel.sum()
    env_duf = np.convolve(np.pad(env_duf_raw, win // 2, mode="edge"), kernel, mode="valid")[:n_steps]
    env_lin = np.convolve(np.pad(env_lin_raw, win // 2, mode="edge"), kernel, mode="valid")[:n_steps]

    return {
        "t": t,
        "omega": omega_t,
        "phi": phi_t,
        "xd": out[:, 0],
        "vd": out[:, 1],
        "xl": out[:, 2],
        "vl": out[:, 3],
        "env_duf": env_duf,
        "env_lin": env_lin,
    }


def compute_resonance_branches(
    omega0: float = 1.0,
    zeta: float = 0.045,
    beta: float = 0.35,
    f0: float = 0.35,
    w_min: float = 0.45,
    w_max: float = 2.05,
) -> dict[str, np.ndarray]:
    """
    Closed-form Harmonic Balance resonance branches for both the linear
    Lorentzian oscillator and the nonlinear hardening Duffing oscillator.
    """
    w_grid = np.linspace(w_min, w_max, 500)
    a_lin = f0 / np.sqrt((omega0**2 - w_grid**2) ** 2 + (2.0 * zeta * omega0 * w_grid) ** 2)

    # Scan amplitude A from near 0 up to theoretical peak to get exact (w_minus, w_plus)
    a_scan = np.linspace(0.05, 4.2, 4000)
    omega_eff2 = omega0**2 + 0.75 * beta * (a_scan**2)
    damp_term = 2.0 * (zeta * omega0) ** 2
    radicand = (f0 / a_scan) ** 2 - 4.0 * (zeta * omega0) ** 2 * (omega_eff2 - (zeta * omega0) ** 2)

    valid = radicand >= 0.0
    a_v = a_scan[valid]
    omega_eff2_v = omega_eff2[valid]
    root_v = np.sqrt(radicand[valid])

    w2_minus = omega_eff2_v - damp_term - root_v
    w2_plus = omega_eff2_v - damp_term + root_v

    mask_m = w2_minus > 0
    mask_p = w2_plus > 0

    w_minus = np.sqrt(w2_minus[mask_m])
    a_minus = a_v[mask_m]
    w_plus = np.sqrt(w2_plus[mask_p])
    a_plus = a_v[mask_p]

    # Combine along the continuous curve parameterized by A (from left w_minus up to peak,
    # then down along w_plus) so we can split into upper-stable, unstable-middle, lower-stable.
    w_curve = np.concatenate([w_minus, w_plus[::-1]])
    a_curve = np.concatenate([a_minus, a_plus[::-1]])

    # Backbone curve: w_bb(A) = sqrt(omega0^2 + 0.75*beta*A^2)
    a_bb = np.linspace(0.0, float(a_v.max()) * 1.05, 250)
    w_bb = np.sqrt(omega0**2 + 0.75 * beta * (a_bb**2))

    # Cleanly classify stability via d(w)/dA on w_plus & w_minus
    # Left branch w_minus is always stable up to the peak; w_plus is unstable while dw/dA > 0
    # Wait: along decreasing A on w_plus[::-1], w_plus decreases then increases!
    dw_plus = np.gradient(w_plus, a_v[mask_p])
    # Near peak (max A), w_plus moves leftward (dw_plus < 0) -> upper stable branch
    # Further down in A, w_plus turns rightward (dw_plus > 0) -> unstable middle branch
    # At lower fold point, w_plus turns leftward again (dw_plus < 0) -> lower stable branch
    fold_indices = np.where(np.diff(np.sign(dw_plus)) != 0)[0]

    if len(fold_indices) >= 2:
        i_low = fold_indices[0] + 1
        i_high = fold_indices[-1] + 1
        # Lower stable (small A on w_plus), Unstable (mid A on w_plus), Upper stable (high A on w_plus + w_minus)
        w_lower_stable = w_plus[: i_low + 1]
        a_lower_stable = a_plus[: i_low + 1]
        w_unstable = w_plus[i_low : i_high + 1]
        a_unstable = a_plus[i_low : i_high + 1]
        w_upper_stable = np.concatenate([w_minus, w_plus[i_high:][::-1]])
        a_upper_stable = np.concatenate([a_minus, a_plus[i_high:][::-1]])
    else:
        w_upper_stable, a_upper_stable = w_curve, a_curve
        w_unstable, a_unstable = np.array([]), np.array([])
        w_lower_stable, a_lower_stable = np.array([]), np.array([])

    return {
        "w_grid": w_grid,
        "a_lin": a_lin,
        "w_upper": w_upper_stable,
        "a_upper": a_upper_stable,
        "w_unstable": w_unstable,
        "a_unstable": a_unstable,
        "w_lower": w_lower_stable,
        "a_lower": a_lower_stable,
        "w_bb": w_bb,
        "a_bb": a_bb,
    }


# ---------------------------------------------------------------------------
# Figure Assembly & Animation Renderer
# ---------------------------------------------------------------------------
def build_animation(
    n_frames: int = 160,
    fps: int = 20,
    dpi: int = 120,
) -> tuple[plt.Figure, FuncAnimation, int]:
    """Construct the 16:9 scientific figure and frame updater."""
    configure_style()

    omega0, zeta, beta, f0 = 1.0, 0.045, 0.35, 0.35
    w_start, w_end = 0.45, 2.05
    sim = simulate_chirp_rk4(
        omega0=omega0, zeta=zeta, beta=beta, f0=f0,
        w_start=w_start, w_end=w_end, t_total=210.0, dt=0.025,
    )
    branches = compute_resonance_branches(
        omega0=omega0, zeta=zeta, beta=beta, f0=f0,
        w_min=w_start, w_max=w_end,
    )

    # Subsample indices evenly across the simulation for smooth playback
    total_pts = len(sim["t"])
    frame_indices = np.linspace(80, total_pts - 1, n_frames, dtype=int)

    # Locate the jump-down moment in Duffing envelope for highlighting in preview
    d_env = np.diff(sim["env_duf"])
    jump_sim_idx = int(np.argmin(d_env))
    # Preview just after the fold point starts cascading or right near peak overhang
    peak_sim_idx = int(np.argmax(sim["env_duf"]))
    preview_frame_idx = int(np.argmin(np.abs(frame_indices - (peak_sim_idx + 120))))

    fig = plt.figure(figsize=(12.8, 7.2), dpi=dpi)
    gs = gridspec.GridSpec(
        2, 2,
        figure=fig,
        width_ratios=[1.05, 1.15],
        height_ratios=[3.2, 1.15],
        hspace=0.30,
        wspace=0.22,
        left=0.065, right=0.965, top=0.855, bottom=0.095,
    )

    ax_phase = fig.add_subplot(gs[0, 0])
    ax_res = fig.add_subplot(gs[0, 1])
    ax_time = fig.add_subplot(gs[1, :])

    # --- Header & Branding ---
    fig.text(
        0.065, 0.945,
        "Damped Driven Duffing Oscillator: Phase-Space & Nonlinear Resonance",
        fontsize=16.5, fontweight="bold", color=TEXT_MAIN,
    )
    fig.text(
        0.065, 0.908,
        r"$\ddot{x} + 2\zeta\omega_0 \dot{x} + \omega_0^2 x + \beta x^3 = F_0 \cos(\omega t)$"
        r"   |   Upward chirp $\omega/\omega_0: 0.45 \rightarrow 2.05$  "
        r"($\zeta=0.045,\ \beta=0.35,\ F_0=0.35$)",
        fontsize=10.5, color=TEXT_MUTED,
    )
    fig.text(
        0.965, 0.945,
        "YIBAI STUDIO",
        fontsize=10.5, fontweight="bold", color=CYAN, ha="right",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#0F2942", edgecolor=CYAN, linewidth=0.9),
    )
    fig.text(
        0.965, 0.908,
        "Free STEM Sample • Pure NumPy RK4",
        fontsize=8.8, color=TEXT_MUTED, ha="right",
    )

    # --- Panel 1: Phase-Space Portrait (x, v) ---
    lim_x = 4.35
    lim_v = 4.65
    xg = np.linspace(-lim_x, lim_x, 120)
    vg = np.linspace(-lim_v, lim_v, 120)
    XX, VV = np.meshgrid(xg, vg)
    HH = 0.5 * (VV**2) + 0.5 * (omega0**2) * (XX**2) + 0.25 * beta * (XX**4)
    ax_phase.contour(
        XX, VV, HH,
        levels=[0.5, 1.5, 3.5, 7.0, 12.5, 20.0, 30.0],
        colors=INDIGO, alpha=0.22, linewidths=0.8,
    )
    # Subtle unforced vector field arrows
    xq = np.linspace(-3.9, 3.9, 15)
    vq = np.linspace(-4.1, 4.1, 13)
    XQ, VQ = np.meshgrid(xq, vq)
    UQ = VQ
    WQ = -2.0 * zeta * omega0 * VQ - (omega0**2) * XQ - beta * (XQ**3)
    mag = np.hypot(UQ, WQ) + 1e-6
    ax_phase.quiver(
        XQ, VQ, UQ / mag, WQ / mag,
        color="#475569", alpha=0.35, scale=28, width=0.0032, headwidth=3.2,
    )

    ax_phase.axhline(0, color="#334155", linewidth=0.8)
    ax_phase.axvline(0, color="#334155", linewidth=0.8)
    ax_phase.set_xlim(-lim_x, lim_x)
    ax_phase.set_ylim(-lim_v, lim_v)
    ax_phase.set_xlabel(r"Displacement $x$", fontsize=10.5)
    ax_phase.set_ylabel(r"Velocity $\dot{x}$", fontsize=10.5)
    ax_phase.set_title("Phase-Space Portrait  $(x, \\dot{x})$", fontsize=12, fontweight="bold", pad=8)
    ax_phase.grid(True, alpha=0.45)

    # Phase-space fading comet tails using LineCollection + head scatter
    lc_lin = LineCollection([], linewidths=1.5, zorder=3)
    lc_duf = LineCollection([], linewidths=2.3, zorder=4)
    ax_phase.add_collection(lc_lin)
    ax_phase.add_collection(lc_duf)

    pt_lin, = ax_phase.plot([], [], "o", color=EMERALD, markersize=5.5, zorder=5, label=r"Linear ($\beta=0$)")
    pt_duf, = ax_phase.plot([], [], "o", color=CYAN, markersize=7.5, markeredgecolor="#FFFFFF", markeredgewidth=0.9, zorder=6, label=r"Duffing ($\beta=0.35$)")
    ax_phase.legend(loc="upper left", frameon=True, facecolor="#0B1221", edgecolor="#334155", fontsize=8.8)

    hud_phase = ax_phase.text(
        0.97, 0.04, "", transform=ax_phase.transAxes,
        ha="right", va="bottom", fontsize=8.6, family="monospace",
        color=TEXT_MAIN,
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#0B1221", edgecolor="#334155", alpha=0.9),
    )

    # --- Panel 2: Resonance Envelope & Fold-Over ---
    ax_res.plot(
        branches["w_grid"], branches["a_lin"],
        color=EMERALD, linestyle="--", linewidth=1.6, alpha=0.72,
        label=r"Linear Envelope ($\beta=0$)",
    )
    ax_res.plot(
        branches["w_bb"], branches["a_bb"],
        color=AMBER, linestyle=":", linewidth=1.3, alpha=0.75,
        label="Backbone Curve",
    )
    if len(branches["w_upper"]) > 0:
        ax_res.plot(
            branches["w_upper"], branches["a_upper"],
            color=CYAN, linewidth=2.0, alpha=0.42,
            label="Duffing Stable Branches",
        )
    if len(branches["w_lower"]) > 0:
        ax_res.plot(
            branches["w_lower"], branches["a_lower"],
            color=CYAN, linewidth=2.0, alpha=0.42,
        )
    if len(branches["w_unstable"]) > 0:
        ax_res.plot(
            branches["w_unstable"], branches["a_unstable"],
            color=CORAL, linestyle=":", linewidth=2.0, alpha=0.85,
            label="Unstable Middle Branch",
        )

    # Annotate saddle-node jump region
    w_jump = float(sim["omega"][jump_sim_idx])
    ax_res.annotate(
        "Fold / Jump-Down",
        xy=(w_jump, float(sim["env_duf"][peak_sim_idx]) * 0.85),
        xytext=(w_jump + 0.12, 3.05),
        fontsize=8.6, color=CORAL, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1, ls="--"),
    )

    trace_lin, = ax_res.plot([], [], color=EMERALD, linewidth=1.8, alpha=0.95)
    trace_duf, = ax_res.plot([], [], color=CYAN, linewidth=2.5, alpha=0.98)
    head_lin, = ax_res.plot([], [], "o", color=EMERALD, markersize=5.5, zorder=6)
    head_duf, = ax_res.plot([], [], "o", color=CYAN, markersize=7.5, markeredgecolor="#FFFFFF", markeredgewidth=0.9, zorder=7)
    freq_vline = ax_res.axvline(w_start, color=AMBER, linestyle="-.", linewidth=1.0, alpha=0.55)

    ax_res.set_xlim(w_start, w_end)
    ax_res.set_ylim(0.0, 4.25)
    ax_res.set_xlabel(r"Driving Frequency $\omega / \omega_0$", fontsize=10.5)
    ax_res.set_ylabel(r"Oscillation Amplitude $A(\omega)$", fontsize=10.5)
    ax_res.set_title("Resonance Envelope & Bistable Overhang", fontsize=12, fontweight="bold", pad=8)
    ax_res.grid(True, alpha=0.45)
    ax_res.legend(loc="upper right", frameon=True, facecolor="#0B1221", edgecolor="#334155", fontsize=8.3)

    # --- Panel 3: Time-Domain Chirp Waveform ---
    ax_time.axhline(0, color="#334155", linewidth=0.8)
    ax_time.set_xlim(0.0, float(sim["t"][-1]))
    ax_time.set_ylim(-4.2, 4.2)
    ax_time.set_xlabel(r"Simulation Time $t$  (Linear Chirp $\omega(t)$)", fontsize=10.0)
    ax_time.set_ylabel(r"$x(t)$", fontsize=10.5)
    ax_time.set_title("Time-Domain Chirp Response (Linear vs. Hardening Duffing)", fontsize=11.0, fontweight="bold", pad=6)
    ax_time.grid(True, alpha=0.4)

    wave_lin, = ax_time.plot([], [], color=EMERALD, linewidth=1.0, alpha=0.68, label="Linear $x(t)$")
    wave_duf, = ax_time.plot([], [], color=CYAN, linewidth=1.35, alpha=0.95, label="Duffing $x(t)$")
    time_cursor = ax_time.axvline(0.0, color=AMBER, linewidth=1.2, alpha=0.75)
    ax_time.legend(loc="upper right", ncol=2, frameon=True, facecolor="#0B1221", edgecolor="#334155", fontsize=8.6)

    # Subtle bottom-right watermark
    fig.text(
        0.965, 0.018,
        "Yibai Studio  |  STEM Visual Explainer Kit (Free Sample)",
        fontsize=8.5, color="#64748B", ha="right",
    )

    tail_len = 260  # ~6.5 time units of phase trail

    def make_colored_segments(x: np.ndarray, y: np.ndarray, rgb: tuple[float, float, float]) -> tuple[np.ndarray, np.ndarray]:
        pts = np.column_stack([x, y]).reshape(-1, 1, 2)
        segs = np.concatenate([pts[:-1], pts[1:]], axis=1)
        n = len(segs)
        alphas = np.linspace(0.05, 0.95, n) ** 1.4
        rgba = np.zeros((n, 4), dtype=np.float64)
        rgba[:, 0], rgba[:, 1], rgba[:, 2] = rgb
        rgba[:, 3] = alphas
        return segs, rgba

    def update(frame_num: int):
        idx = int(frame_indices[frame_num])
        start = max(0, idx - tail_len)

        # Phase trails
        segs_d, cols_d = make_colored_segments(sim["xd"][start : idx + 1], sim["vd"][start : idx + 1], (0.22, 0.74, 0.97))
        segs_l, cols_l = make_colored_segments(sim["xl"][start : idx + 1], sim["vl"][start : idx + 1], (0.20, 0.83, 0.60))
        lc_duf.set_segments(segs_d)
        lc_duf.set_color(cols_d)
        lc_lin.set_segments(segs_l)
        lc_lin.set_color(cols_l)

        pt_duf.set_data([sim["xd"][idx]], [sim["vd"][idx]])
        pt_lin.set_data([sim["xl"][idx]], [sim["vl"][idx]])

        w_now = float(sim["omega"][idx])
        a_duf_now = float(sim["env_duf"][idx])
        a_lin_now = float(sim["env_lin"][idx])
        regime = "Pre-Resonance" if w_now < 0.95 else ("Bistable Overhang" if idx < jump_sim_idx else "Post-Jump Lower")
        hud_phase.set_text(
            f"w/w0 = {w_now:5.3f}  |  {regime}\n"
            f"A_duf = {a_duf_now:4.2f}  |  A_lin = {a_lin_now:4.2f}"
        )

        # Resonance envelope traces
        trace_duf.set_data(sim["omega"][: idx + 1], sim["env_duf"][: idx + 1])
        trace_lin.set_data(sim["omega"][: idx + 1], sim["env_lin"][: idx + 1])
        head_duf.set_data([w_now], [a_duf_now])
        head_lin.set_data([w_now], [a_lin_now])
        freq_vline.set_xdata([w_now, w_now])

        # Time-domain chirp waveform (stride 2 for snappy rendering)
        wave_lin.set_data(sim["t"][: idx + 1 : 2], sim["xl"][: idx + 1 : 2])
        wave_duf.set_data(sim["t"][: idx + 1 : 2], sim["xd"][: idx + 1 : 2])
        time_cursor.set_xdata([float(sim["t"][idx]), float(sim["t"][idx])])

        return (
            lc_duf, lc_lin, pt_duf, pt_lin, hud_phase,
            trace_duf, trace_lin, head_duf, head_lin, freq_vline,
            wave_lin, wave_duf, time_cursor,
        )

    anim = FuncAnimation(fig, update, frames=n_frames, interval=1000 / fps, blit=False)
    return fig, anim, preview_frame_idx


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Yibai Studio Free Sample: Damped Driven Duffing Phase Portrait & Resonance Envelope"
    )
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Export a single crisp PNG preview frame and exit 0.",
    )
    parser.add_argument(
        "--format",
        choices=["auto", "mp4", "gif"],
        default="auto",
        help="Animation output format when not using --preview (default: auto -> mp4 if ffmpeg present, else gif).",
    )
    parser.add_argument("--fps", type=int, default=20, help="Animation FPS (default: 20).")
    parser.add_argument("--frames", type=int, default=160, help="Total animation frames (default: 160).")
    parser.add_argument("--dpi", type=int, default=120, help="Output DPI (default: 120).")
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Optional output file path (defaults to script directory).",
    )
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    fig, anim, preview_idx = build_animation(n_frames=args.frames, fps=args.fps, dpi=args.dpi)

    if args.preview:
        out_path = Path(args.output) if args.output else (script_dir / "teaser_harmonic_phase_preview.png")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        anim._func(preview_idx)  # Render the dramatic overhang-near-jump frame
        fig.savefig(out_path, dpi=max(args.dpi, 140))
        plt.close(fig)
        size_kb = out_path.stat().st_size / 1024.0
        print(f"[Yibai Studio] Exported preview PNG: {out_path} ({size_kb:.1f} KB)")
        return

    fmt = args.format
    if fmt == "auto":
        fmt = "mp4" if shutil.which("ffmpeg") else "gif"

    ext = ".mp4" if fmt == "mp4" else ".gif"
    out_path = Path(args.output) if args.output else (script_dir / f"teaser_harmonic_phase{ext}")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if fmt == "mp4":
        writer = FFMpegWriter(
            fps=args.fps,
            codec="libx264",
            extra_args=["-pix_fmt", "yuv420p", "-crf", "19"],
            metadata={"title": "Damped Driven Duffing Phase Portrait & Resonance", "artist": "Yibai Studio"},
        )
        anim.save(str(out_path), writer=writer, dpi=args.dpi)
    else:
        writer = PillowWriter(fps=args.fps)
        anim.save(str(out_path), writer=writer, dpi=args.dpi)

    plt.close(fig)
    size_kb = out_path.stat().st_size / 1024.0
    print(f"[Yibai Studio] Exported animation ({fmt.upper()}): {out_path} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
