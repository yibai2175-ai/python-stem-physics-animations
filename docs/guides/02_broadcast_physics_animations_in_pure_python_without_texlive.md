---
title: "Broadcast-Grade Physics Animations in Pure Python Without TeXLive: Bloom, Computer Modern Equations, and Dark-to-Paper Splits"
description: "Learn how to render 1080p scientific animations in pure Python using Matplotlib Computer Modern mathtext, two-stage PIL Gaussian neon bloom, and dual Dark Cinema to Print Paper split wipes—with zero LaTeX or TeXLive dependencies."
tags: python, matplotlib, physics, animation
---

# Broadcast-Grade Physics Animations in Pure Python Without TeXLive: Bloom, Computer Modern Equations, and Dark-to-Paper Splits

Every technical educator and physics creator who has automated `Manim` or `LaTeX`-backed `Matplotlib` pipelines knows the same pain: **TeXLive breaks environments**.

A local laptop render works until you move to a lightweight Docker image, a CI runner, or a serverless worker. Suddenly you are downloading a 4 GB TeX distribution just to typeset $E(x, t) = T_t e^{-(x-v_2 t)^2/2\sigma^2}$, debugging missing `dvisvgm` binaries, and waiting minutes for external subprocess calls per frame.

At **Yibai Studio**, we threw out external TeX installations entirely for our 1080p physics and math animation pipeline—while keeping true **Computer Modern** typography, optical **Gaussian neon glow**, and **dual-mode `Dark Cinema ↔ Lecture & Print Paper` split-screen compositing** in pure Python (`NumPy`, `Matplotlib`, `Pillow`, and `ffmpeg`).

You can watch the 4-scene 1080p production reel on our **[Live Showcase](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)**, experiment with real-time parameters in the **[Interactive Lab](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab)**, or clone our MIT teaser repository **[`yibai2175-ai/python-stem-physics-animations`](https://github.com/yibai2175-ai/python-stem-physics-animations)**.

---

## Architecture: Static Chrome Pre-Render + Per-Frame RGBA Compositing

Most slow Python animation scripts re-create figure axes, grids, LaTeX labels, and spines on every frame. Instead, treat each 1080p frame as a lightweight compositing stack:

```text
+-------------------------------------------------------------------+
| Layer 1: Pre-baked Static Backdrop (48px grid + radial glow + HUD)|  <- Built ONCE
+-------------------------------------------------------------------+
| Layer 2: Pre-rendered Axes Chrome & Computer Modern Equations     |  <- Built ONCE
+-------------------------------------------------------------------+
| Layer 3: Dynamic Curves Layer (transparent RGBA)                  |  <- Per frame
|          -> GaussianBlur(r=12) + GaussianBlur(r=4) + Crisp Core   |
+-------------------------------------------------------------------+
| Layer 4: Diagonal Split Wipe Mask (Dark Cinema <-> Print Paper)   |  <- Optional / Split
|          -> Cubic-eased blade x(y, t) + Amber Divider Line        |
+-------------------------------------------------------------------+
               |
               v
       ffmpeg rawvideo RGBA -> H.264 yuv420p (-crf 18)
```

Separating static typography from dynamic curves cuts per-frame rendering latency dramatically and guarantees crisp anti-aliased math on every frame.

---

## Technique 1: Zero-TeXLive Computer Modern Equations (`mathtext.fontset = "cm"`)

Matplotlib ships its own built-in TeX math parser and Computer Modern glyph metrics (`mathtext.fontset = "cm"`). You do **not** need `pdflatex`, `xelatex`, or `text.usetex = True` to get authentic publication serif math.

The secret to placing equations cleanly inside custom PIL HUD cards, pills, or dark/paper split compositions is rendering each equation onto a transparent Matplotlib canvas, reading its exact tight window bounding box via `get_window_extent()`, and cropping it into a crisp RGBA sprite:

```python
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

def render_cm_mathtext(
    expr: str,
    fontsize: float = 18.0,
    color: str = "#F8FAFC",
    dpi: int = 160,
) -> Image.Image:
    """Render Computer Modern math onto a tight transparent RGBA sprite without TeXLive."""
    plt.rcParams.update({
        "text.usetex": False,
        "font.family": "DejaVu Sans",
        "mathtext.fontset": "cm",
    })
    fig = plt.figure(figsize=(8.0, 1.4), dpi=dpi)
    fig.patch.set_alpha(0.0)
    txt = fig.text(0.02, 0.5, expr, fontsize=fontsize, color=color, va="center", ha="left")
    fig.canvas.draw()

    renderer = fig.canvas.get_renderer()
    bb = txt.get_window_extent(renderer=renderer)
    raw = np.asarray(fig.canvas.buffer_rgba()).copy()
    plt.close(fig)

    h, w, _ = raw.shape
    pad = 4
    x0 = max(0, int(math.floor(bb.x0)) - pad)
    x1 = min(w, int(math.ceil(bb.x1)) + pad)
    y0 = max(0, int(math.floor(h - bb.y1)) - pad)
    y1 = min(h, int(math.ceil(h - bb.y0)) + pad)
    return Image.fromarray(raw[y0:y1, x0:x1], mode="RGBA")
```

Why this works so well:

- **Zero external binaries:** Runs identically on Linux containers, macOS, Windows, and headless cloud sandboxes.
- **Pixel-exact placement:** Because `render_cm_mathtext()` returns the tightly cropped sprite bounds, you can center equations inside badges, prevent overlap with axes labels, and cache static equations once at startup.

---

## Technique 2: Two-Stage Optical Gaussian Neon Bloom

Drawing a plain colored line on a dark `#050814` background looks flat at 1080p. Drawing a thick translucent line underneath looks muddy. Real optical glow—like the wavepackets and Fermi contours in our Photonic Time-Reflection and Quantum Crossover scenes—uses **two separate Gaussian blurs** with non-linear alpha boosts composited strictly behind the crisp vector core:

1. **Wide atmospheric bloom:** `GaussianBlur(radius=12.0)` with alpha scaled by `2.35` (clamped at `235`) creates soft ambient light spill.
2. **Tight inner corona:** `GaussianBlur(radius=4.0)` with alpha scaled by `1.45` (clamped at `245`) hugs the curve tightly.
3. **Crisp vector core:** The unblurred `curves_rgba` layer is alpha-composited on top so the physics trajectory remains razor-sharp.

```python
from PIL import Image, ImageFilter
import numpy as np

def apply_gaussian_neon_bloom(
    curves_rgba: Image.Image,
    outer_radius: float = 12.0,
    inner_radius: float = 4.0,
    outer_boost: float = 2.35,
    inner_boost: float = 1.45,
) -> Image.Image:
    """Two-stage PIL Gaussian bloom composited behind crisp vector cores."""
    outer = curves_rgba.filter(ImageFilter.GaussianBlur(radius=outer_radius))
    o_arr = np.array(outer, dtype=np.float32)
    o_arr[:, :, 3] = np.clip(o_arr[:, :, 3] * outer_boost, 0.0, 235.0)
    outer_img = Image.fromarray(o_arr.astype(np.uint8), mode="RGBA")

    inner = curves_rgba.filter(ImageFilter.GaussianBlur(radius=inner_radius))
    i_arr = np.array(inner, dtype=np.float32)
    i_arr[:, :, 3] = np.clip(i_arr[:, :, 3] * inner_boost, 0.0, 245.0)
    inner_img = Image.fromarray(i_arr.astype(np.uint8), mode="RGBA")

    bloom = Image.alpha_composite(outer_img, inner_img)
    return Image.alpha_composite(bloom, curves_rgba)
```

> **Production tip:** When rendering curves inside a framed plot box, intersect the alpha channel of the bloom layer with a rectangular `ImageDraw.rectangle()` plot mask (`np.minimum(alpha, plot_mask)`). That prevents glow halos from spilling past axis spines.

---

## Technique 3: Dual `Dark Cinema ↔ Print Paper` Diagonal Split Wipe

Educators frequently need two completely different visual modes from the same equation simulation:

- **Dark Cinema (`#050814` obsidian + electric cyan `#38BDF8` + neon bloom):** Ideal for YouTube explainers, dark-mode docs, and conference keynotes.
- **Lecture & Print Paper (`#F8FAFC` / `#FBF8F1` warm paper + publication blue `#0284C7` + crisp ink spines, zero glow):** Ideal for printed lecture handouts, PDF workbooks, and bright classrooms.

By parameterizing every color token in a single `ThemeSpec` dataclass, you can render both views cleanly and even sweep a **cubic-eased diagonal split wipe** across them:

$$
x_{\mathrm{blade}}(y, u) = x_0(u) + s \cdot (y - y_{\mathrm{ref}}), \qquad \text{ease}(u) = 3u^2 - 2u^3
$$

Here is a **complete, self-contained runnable script** combining all three techniques (Computer Modern `cm` equation sprite + two-stage Gaussian bloom + Dark-to-Paper diagonal wipe) into a 1920×1080 output frame:

```python
# pure_python_bloom_split_demo.py
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFilter

def render_cm_mathtext(expr: str, fontsize: float = 18.0, color: str = "#F8FAFC", dpi: int = 160) -> Image.Image:
    plt.rcParams.update({
        "text.usetex": False,
        "font.family": "DejaVu Sans",
        "mathtext.fontset": "cm",
    })
    fig = plt.figure(figsize=(8.0, 1.4), dpi=dpi)
    fig.patch.set_alpha(0.0)
    txt = fig.text(0.02, 0.5, expr, fontsize=fontsize, color=color, va="center", ha="left")
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    bb = txt.get_window_extent(renderer=renderer)
    raw = np.asarray(fig.canvas.buffer_rgba()).copy()
    plt.close(fig)
    h, w, _ = raw.shape
    pad = 4
    x0 = max(0, int(math.floor(bb.x0)) - pad)
    x1 = min(w, int(math.ceil(bb.x1)) + pad)
    y0 = max(0, int(math.floor(h - bb.y1)) - pad)
    y1 = min(h, int(math.ceil(h - bb.y0)) + pad)
    return Image.fromarray(raw[y0:y1, x0:x1], mode="RGBA")

def apply_gaussian_neon_bloom(
    curves_rgba: Image.Image,
    outer_radius: float = 12.0,
    inner_radius: float = 4.0,
    outer_boost: float = 2.35,
    inner_boost: float = 1.45,
) -> Image.Image:
    outer = curves_rgba.filter(ImageFilter.GaussianBlur(radius=outer_radius))
    o_arr = np.array(outer, dtype=np.float32)
    o_arr[:, :, 3] = np.clip(o_arr[:, :, 3] * outer_boost, 0.0, 235.0)
    outer_img = Image.fromarray(o_arr.astype(np.uint8), mode="RGBA")

    inner = curves_rgba.filter(ImageFilter.GaussianBlur(radius=inner_radius))
    i_arr = np.array(inner, dtype=np.float32)
    i_arr[:, :, 3] = np.clip(i_arr[:, :, 3] * inner_boost, 0.0, 245.0)
    inner_img = Image.fromarray(i_arr.astype(np.uint8), mode="RGBA")

    bloom = Image.alpha_composite(outer_img, inner_img)
    return Image.alpha_composite(bloom, curves_rgba)

def render_theme_frame(width: int, height: int, dark_mode: bool) -> Image.Image:
    bg = (5, 8, 20, 255) if dark_mode else (248, 250, 252, 255)
    grid_col = (22, 36, 64, 255) if dark_mode else (203, 213, 225, 255)
    curve_col = (56, 189, 248, 255) if dark_mode else (2, 132, 199, 255)
    eq_col = "#E2E8F0" if dark_mode else "#0F172A"

    canvas = Image.new("RGBA", (width, height), bg)
    gdraw = ImageDraw.Draw(canvas, "RGBA")
    for gx in range(0, width, 48):
        gdraw.line((gx, 0, gx, height), fill=grid_col, width=1)
    for gy in range(0, height, 48):
        gdraw.line((0, gy, width, gy), fill=grid_col, width=1)

    curve_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    cdraw = ImageDraw.Draw(curve_layer, "RGBA")
    xs = np.linspace(-8.0, 8.0, 900)
    ys = np.exp(-0.18 * (xs + 0.6) ** 2) * np.cos(4.2 * xs + 0.35 * xs ** 2)
    px = (xs + 8.0) / 16.0 * (width - 160) + 80
    py = height * 0.56 - ys * (height * 0.28)
    cdraw.line(list(zip(px.tolist(), py.tolist())), fill=curve_col, width=4 if dark_mode else 5, joint="curve")

    if dark_mode:
        curve_layer = apply_gaussian_neon_bloom(curve_layer)

    canvas = Image.alpha_composite(canvas, curve_layer)
    eq_sprite = render_cm_mathtext(
        r"$E(x, t) = T_t e^{-(x - v_2 t)^2 / 2\sigma^2} \cos(k_0 x - \omega_2 t)$",
        fontsize=20.0,
        color=eq_col,
        dpi=140,
    )
    canvas.paste(eq_sprite, (84, 72), eq_sprite)
    return canvas

def composite_diagonal_wipe(dark_img: Image.Image, paper_img: Image.Image, u: float = 0.55) -> Image.Image:
    w, h = dark_img.size
    eased = u * u * (3.0 - 2.0 * u)
    x_center = w * (0.72 - 0.36 * eased)
    slant = -0.18
    yy, xx = np.mgrid[0:h, 0:w]
    x_blade = x_center + slant * (yy - h * 0.5)
    paper_mask = Image.fromarray(np.where(xx > x_blade, 255, 0).astype(np.uint8), mode="L")
    comp = Image.composite(paper_img, dark_img, paper_mask)

    blade_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bdraw = ImageDraw.Draw(blade_layer, "RGBA")
    p_top = (float(x_center + slant * (0 - h * 0.5)), 0.0)
    p_bot = (float(x_center + slant * (h - h * 0.5)), float(h))
    bdraw.line([p_top, p_bot], fill=(245, 158, 11, 255), width=4)
    return Image.alpha_composite(comp, blade_layer)

if __name__ == "__main__":
    dark = render_theme_frame(1920, 1080, dark_mode=True)
    paper = render_theme_frame(1920, 1080, dark_mode=False)
    split = composite_diagonal_wipe(dark, paper, u=0.55)
    split.convert("RGB").save("dark_paper_bloom_preview.png")
    print("[PASS] Rendered dark_paper_bloom_preview.png (1920x1080, zero TeXLive).")
```

Run it directly in any environment with `numpy`, `matplotlib`, and `pillow`:

```bash
pip install numpy matplotlib pillow
python3 pure_python_bloom_split_demo.py
```

---

## Technique 4: Piping Raw RGBA Frames Directly into `ffmpeg`

When animating 120–300 frames at `1920×1080`, writing intermediate PNGs to disk wastes significant I/O and encoding time. Instead, stream raw `RGBA` bytes from `multiprocessing.Pool` workers straight into `ffmpeg`'s standard input pipe:

```bash
ffmpeg -y \
  -f rawvideo -vcodec rawvideo -pix_fmt rgba -s 1920x1080 -r 30 -i - \
  -c:v libx264 -pix_fmt yuv420p -crf 18 -preset fast -movflags +faststart \
  output_1080p.mp4
```

Combining pre-baked backdrops, cached `cm` math sprites, and direct raw RGBA piping lets a 4-core container render a 126-frame 1080p scene in **14–35 seconds** with zero disk thrashing and zero TeXLive dependencies.

---

## Try the Interactive Lab & Grab the Complete Production Kits

Explore these rendering patterns live in the browser or reuse our production-tested source scripts:

- **Interactive 24-Model Browser Simulator & LaTeX Lab:** Test Photonic Time-Reflection, Joukowsky Vortex Lift, and Dark/Paper theme toggles in real time at **[`/lab#lab-featured-strip`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab#lab-featured-strip)** (with `?model=` permalinks).
- **Watch the 1080p Production Reel:** See all 4 broadcast scenes (including Hofstadter Butterfly fractals and Lindblad decoherence) at **[`/showcase`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)**.
- **Clone the Free MIT Teaser Repo:** **[`github.com/yibai2175-ai/python-stem-physics-animations`](https://github.com/yibai2175-ai/python-stem-physics-animations)** (`examples/teaser_harmonic_phase.py` renders a full Duffing phase-portrait animation out of the box).
- **Pack 01 `v3.0` — STEM Visual Explainer Kit ($19 with code `EARLY19`, reg. $29):** Parametric pure-Python STEM scenes with dual `16:9` + `9:16` presets and Dark/Paper palettes on **[Gumroad](https://yibai4.gumroad.com/l/zndgil)**.
- **All-Access Bundle `v5.0` (Packs 01–06) (`341` entries / `338` files, `$135 → $45 w/ BUNDLE45`, reg. `$59`):** Complete Yibai Studio collection across Packs 01–02 `v3.0`, Packs 03–05 `v2.0`, Pack 06 `v6.0`, STEM animations, SymPy verification, visual algorithms, and curriculum/deck kits on **[Gumroad (`hrtmnw`)](https://yibai4.gumroad.com/l/hrtmnw)** and **[`/showcase`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)** (order claim portal at `/claim`).

For custom 48-hour equation-driven animation commissions or curriculum collaborations, reach **Yibai Studio** at `yibai2175@gmail.com`.
