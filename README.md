# Pure-Python STEM Physics & Math Animations

Equation-accurate **1080p scientific animations** (`16:9` widescreen & `9:16` Shorts/Reels) and **SymPy symbolic physics verification** suites by **Yibai Studio** — built in pure Python (`NumPy`, `SciPy`, `Matplotlib`, `SymPy`, `Pillow`) with **zero LaTeX / TeXLive installation required**.

- **Interactive 60fps Sandbox & 8-Check LaTeX Drift Linter:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab
- **1080p Broadcast Video Showcase:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase
- **Instant Order Claim & Custom Brief Portal:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim
- **Contact & Custom Commissions:** `yibai2175@gmail.com` (**Yibai Studio**)

![STEM Physics Preview](assets/stem_physics_preview.gif)

---

## Engineering Guides & Live Browser Sandbox

- **Try the Interactive Browser Lab (`/lab`):** Test **Photonic Time-Reflection**, **Joukowsky Airfoil Lift**, **Shifted Extrema & Conic Chords**, and **8×8 2D Cosine Basis** at 60fps, toggle **Dark Cinema ↔ Lecture Paper**, export 1080p PNGs, or run the **8-Check Physics LaTeX Drift Linter** in 30 seconds at **[actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab)**.
- **Guide 01 — Zero-TeXLive 1080p Rendering Architecture:** [`docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md`](docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md) · **[Read on Dev.to](https://dev.to/yibai2175/broadcast-grade-physics-animations-in-pure-python-without-texlive-bloom-computer-modern-32p7)** — `mathtext.fontset="cm"`, two-stage Gaussian neon bloom, Dark↔Paper split wipes, and raw RGBA piping into `ffmpeg`.
- **Guide 02 — Catching LLM Physics Hallucinations:** [`docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md`](docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md) · **[Read on Dev.to](https://dev.to/yibai2175/catching-llm-physics-hallucinations-with-sympy-symbolic-residuals-and-deterministic-latex-linting-3oaa)** — deterministic LaTeX symbol-drift linting, SymPy symbolic residual zeroing (`||R|| = 0`), and gauge-invariant SSH winding & FHS Chern verification.

---

## 1080p Broadcast Showreel — 4 Featured Scenes

Rendered at native `1920×1080` (`30 fps`, pure Python `NumPy` / `SciPy` / `Matplotlib` / `SymPy` / `Pillow` with Computer Modern `mathtext`, zero TeXLive setup) — watch the full **15.6s H.264 showreel** (plus bespoke clips for Mohr's Circle buckling, Neural Saddle escape, Conic Optics, Bloch Lindblad decoherence, and 64-Wave DCT) on the **[Live 1080p Video Showcase](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)**:

1. **Photonic Time-Reflection** — Electric field wavepacket splitting across a temporal refractive-index boundary (`n₁ → n₂`), paired with a 2D `(x, t)` worldline cone and `k`-conserving `ω(k)` dispersion jump.
2. **2D Brillouin & Hofstadter Butterfly** — Square-lattice tight-binding iso-energy Fermi contours sweeping across the Van Hove saddle alongside an animated `Φ/Φ₀` magnetic-flux scan through the `q ≤ 34` Hofstadter fractal spectrum.
3. **Aerodynamic Vortex Lift Dark↔Paper Split Wipe** — Potential flow & RK4 Lagrangian tracers around a Joukowsky lifting airfoil plus a nonlinear pendulum phase portrait rendered with a live diagonal **Dark Cinema ↔ Lecture & Print Paper** split wipe.
4. **Quantum Crossover & Live SymPy Residual Audit** — Degenerate Fermi-Dirac / Bose-Einstein crossover and 3D Maxwell-Boltzmann speed shell coupled with a real-time `SymPy` symbolic residual verification panel (`||R|| = 0`).

![Aerodynamic Vortex Lift Dark↔Paper Split Wipe](assets/dual_mode_wipe_preview.png)

![Quantum Crossover & Live SymPy Residual Audit](assets/quantum_sympy_audit_preview.png)

---

## Free Runnable Sample: Damped Driven Duffing Phase Portrait & Resonance

[`examples/teaser_harmonic_phase.py`](examples/teaser_harmonic_phase.py) runs a pure-NumPy 4th-order Runge-Kutta (`RK4`) chirp integration comparing a **hardening Duffing oscillator** against a linear Lorentzian reference, overlaid on closed-form **Harmonic Balance** bistable resonance branches and fold-over jump dynamics.

![Harmonic Phase Teaser](assets/teaser_harmonic_phase_preview.png)

### Quickstart (Zero TeXLive Required)

```bash
git clone https://github.com/yibai2175-ai/python-stem-physics-animations
cd python-stem-physics-animations
pip install -r requirements.txt

# Render a crisp preview frame (PNG)
python3 examples/teaser_harmonic_phase.py --preview

# Render the full animated GIF or 1080p MP4 (uses ffmpeg when available)
python3 examples/teaser_harmonic_phase.py --format gif --fps 18
python3 examples/teaser_harmonic_phase.py --format mp4 --output duffing_phase.mp4
```

---

## Full Production Kits, LaTeX Modules, PPTX Decks & All-Access Bundle

Every Gumroad purchase includes instant automated ZIP delivery or custom brief submission through the **[Order Claim Portal](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim)** (verify via Gumroad Sale ID + Checkout Email or License Key).

| Offer | What You Get | Link |
| :--- | :--- | :--- |
| **All-Access STEM Creator Mega-Bundle (Packs 01–05)** | **Complete Yibai Studio suite + 4 runnable Google Colab `.ipynb` notebooks (58% off individual packs):** Pack 01 STEM animations + Pack 02 SymPy Referee + Pack 03 Visual Algorithms & Quantum Wave + Pack 04 AP/IB/Olympiad LaTeX/Python + Pack 05 Dual 72-Animation PPTX Decks — **$59 -> $45 with code `BUNDLE45`**, instant ZIP delivery | **[Get All-Access Bundle ($45 w/ `BUNDLE45`)](https://yibai4.gumroad.com/l/hrtmnw)** |
| **Pack 01 — STEM Visual Explainer Kit v1.0** | **5 full parametric physics & math animation scenes + Colab `.ipynb` Quickstart** (Photonic Time-Reflection, 2D Lattice Dispersion & Hofstadter Butterfly, Elliptic Curve Discrete Log, Planar Vector & Ensemble, Dark Neon & Warm Paper themes in `16:9` + `9:16`) — **$29 -> $19 with code `EARLY19`**, instant ZIP delivery | **[Get Pack 01 ($19 w/ `EARLY19`)](https://yibai4.gumroad.com/l/zndgil)** |
| **Pack 02 — AI Physics Referee Cross-Audit & SymPy Suite** | Catch factor-of-2 errors, gauge slips, and symbolic mismatches in `<60s` (1D SSH Topological Winding Audit, Haldane Chern Number & Berry Curvature Cross-Check, Automated LaTeX Symbol Consistency Linter, Multi-Model Referee SOP + **Colab `.ipynb` Lab**) — **$24 one-time**, instant ZIP delivery | **[Get Pack 02 ($24)](https://yibai4.gumroad.com/l/lekie)** |
| **Pack 04 — AP/IB/Olympiad Math & Physics LaTeX + Python Kit** | **4 classroom-ready modules + Colab `.ipynb` Workbook** with editable `.tex` workbooks, compiled study PDFs, 60-pt teacher grading rubrics & Python visualizers (Shifted Extrema, Conic Focal Chords, Block-Plank Friction, Planar Vector Loci) — **$19 -> $14 with code `CALC14`**, instant ZIP delivery | **[Get Pack 04 ($14 w/ `CALC14`)](https://yibai4.gumroad.com/l/evgdqu)** |
| **Pack 05 — 72-Animation Dual-Theme PPTX Motion Pack** | **Two 8-slide `16:9` native PowerPoint motion decks** (British Editorial Ivory + Obsidian Neon Cinema, 90 native F5 animations/deck, Morph transitions, editable vector charts & 12s preview reel) — **$15 -> $9 with code `DECK9`**, instant ZIP delivery | **[Get Pack 05 ($9 w/ `DECK9`)](https://yibai4.gumroad.com/l/gngmvv)** |
| **48h Custom Animation Commission** | Bespoke equation-verified 1080p visualization tailored to your channel, paper, or lecture (`16:9` and/or `9:16`): **$79 Starter** (15s single-concept reel) / **$149 Lecture Cut** (30–45s multi-stage walkthrough) | **[Commission Custom Reel ($79 / $149)](https://yibai4.gumroad.com/l/kodakm)** |

Watch 1080p production reels before buying: **https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase**  
Experiment live at 60fps (**6 models + 5s WebM clip export + 1-click LaTeX Auto-Fix**): **https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab**

---

## Companion Repositories & Tutorials

- **Visual Algorithms & 8×8 2D DCT Python Teasers (Pack 03 `$14 w/ ALGO14`):** [`yibai2175-ai/visual-algorithms-python`](https://github.com/yibai2175-ai/visual-algorithms-python) · [Dev.to Guide](https://dev.to/yibai2175/jpeg-64-wave-2d-dct-prng-spectral-artifacts-and-180-degree-shutter-motion-blur-from-scratch-in-41om)
- **ActionBridge MCP Linter, Interactive Lab & OAuth 2.1 Migration Workbench:** [`yibai2175-ai/actionbridge-mcp`](https://github.com/yibai2175-ai/actionbridge-mcp) · [Dev.to Guide](https://dev.to/yibai2175/migrating-retired-custom-gpts-and-gemini-gems-to-oauth-21-remote-mcp-servers-and-byok-portals-2oc5)
- **All Engineering Deep-Dives on Dev.to:** https://dev.to/yibai2175

---

## Built for Creators, Educators & Research Teams

- **Zero TeXLive / Manim Setup Friction:** Runs anywhere standard scientific Python runs — crisp `mathtext` equations, custom dark slate & editorial paper color systems, and native `16:9` + `9:16` framing.
- **Deterministic Numerics + Symbolic Verification:** Integrates cleanly with `SymPy` analytical cross-checks so equations, signs, units, and bifurcation boundaries match the underlying physics.

---

## License & Support

- **Free Teaser, Engineering Guides & Repo Templates:** MIT License ([`LICENSE`](LICENSE))
- **Studio:** **Yibai Studio** (`yibai2175@gmail.com`)
- **Interactive Lab:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab
- **Live 1080p Showcase:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase
