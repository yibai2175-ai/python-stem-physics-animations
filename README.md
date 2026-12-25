# Pure-Python STEM Physics & Math Animations

[![CI](https://github.com/yibai2175-ai/python-stem-physics-animations/actions/workflows/ci.yml/badge.svg)](https://github.com/yibai2175-ai/python-stem-physics-animations/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Equation-accurate **1080p scientific animations** (`16:9` widescreen & `9:16` Shorts/Reels) and **SymPy symbolic physics verification** suites by **Yibai Studio** — built in pure Python (`NumPy`, `SciPy`, `Matplotlib`, `SymPy`, `Pillow`) with **zero LaTeX / TeXLive installation required**.

- **Interactive 24-Model 60fps Sandbox (`/lab v6.5`):** [actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab#lab-featured-strip](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab#lab-featured-strip) *(Dark Cinema / Lecture Paper toggle, `#lab-featured-strip` & `?model=` permalinks, one-click governing LaTeX equation copy, 8-check LaTeX Drift Linter, `1920x1080` PNG/WebM export)*
- **30/30 EN/JP Free Browser Tools (`60` localized pages, `135` sitemap routes, `60/60` reciprocal `hreflang`):** [EN `/tools/`](https://yibai2175-ai.github.io/tools/) · [&#26085;&#26412;&#35486; `/jp/tools/`](https://yibai2175-ai.github.io/jp/tools/)
- **Live MCP Playground (`actionbridge-mcp` — live Cloud Run `actionbridge-mcp-00077-zzk` at `ec59d9c`: `608/608`, `53` suites; GitHub `main` `624a175`: `632/632`, `55` suites, CI `51841799372`):** `22` live read-only `/mcp` tools, `44` presets, `5,883` tok / `95/100 PASS` — [Dogfood Audit (`?tool=audit_mcp_token_budget&preset=dogfood`)](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/playground?tool=audit_mcp_token_budget&preset=dogfood) · [Glama MCP Connector (`TDQS 4.2/5.0`)](https://glama.ai/mcp/connectors/io.github.yibai2175-ai/actionbridge-mcp)
- **1080p Video Showcase:** [actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)
- **Self-Serve Order Claim Portal:** [actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim)
- **Ecosystem:** **MIT Verification & STEM Repos** (`stem-animation-qa-cli@ebbe3e4`, CI `51859038538`, `46/46`; `14/14` Flagship CLIs with `--markdown` PR gates) · **`24`-model `/lab v6.5`** · **`30/30` EN/JP tools (`60` pages)** · **`22` `/mcp` tools (`5,883` tok / `95/100 PASS`)** · **`All-Access Bundle v6.5 (Packs 01-06)` (`$135 → $45 w/ BUNDLE45`, reg. `$59`)**

![STEM Physics Preview](assets/stem_physics_preview.gif)

---

## Visual Preview & Case Study

![1080p Physics Animations in Pure Python Without TeXLive](https://yibai2175-ai.github.io/assets/devto/fig_5306140.png)

![Elliptic Curve Group Law and Hofstadter Butterfly Fractal Spectrum in Pure Python](https://yibai2175-ai.github.io/assets/devto/fig_5331726.png)

> **See this verification & visual pipeline in production:** [SymPy-Verified STEM Physics Explainer Reel Case Study](https://yibai2175-ai.github.io/case-studies/stem-physics-explainer-reel/)

---

## Live 24-Model Interactive Lab (`/lab v6.5`) & One-Click LaTeX Copy

Experiment live at **60fps** in **Dark Cinema** or **Lecture Paper** mode, jump straight via **`#lab-featured-strip` & `?model=` permalinks**, copy any model's **governing LaTeX equation in one click**, run the built-in 8-check **Physics LaTeX Drift Linter**, and export free `1920x1080` PNGs or `5s` WebM clips:

- **Foucault Pendulum & Coriolis Precession:** [`/lab?model=foucault_pendulum_coriolis`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=foucault_pendulum_coriolis)
- **2D Karman Vortex Street — D2Q9 LBM CFD:** [`/lab?model=navier_stokes_karman_vortex`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=navier_stokes_karman_vortex)
- **Double Pendulum Chaos (Twin RK4):** [`/lab?model=double_pendulum`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=double_pendulum)
- **Lorenz Strange Attractor (3D Butterfly Wings):** [`/lab?model=lorenz_attractor`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=lorenz_attractor)
- **Quantum Tunneling & QHO:** [`/lab?model=schrodinger_tunneling`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=schrodinger_tunneling) · [`/lab?model=quantum_harmonic_oscillator`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=quantum_harmonic_oscillator)
- **Schwarzschild Black Hole Lensing:** [`/lab?model=black_hole_lensing`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=black_hole_lensing)
- **Hofstadter Butterfly & Elliptic Curve Group Law:** [`/lab?model=hofstadter`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=hofstadter) · [`/lab?model=ecc`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=ecc)
- **All 24 Models (+ Maxwell FDTD, Lamb-Oseen Vortex, Three-Body, 2D Ising, Coupled Oscillators, Fourier Epicycles, Double-Slit, 8x8 DCT, Bloch Sphere, SSH Winding, Mohr's Circle, Neural Saddle, Photonic Time-Reflection, Joukowsky Airfoil, Conic Chords):** **[Open `/lab#lab-featured-strip`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab#lab-featured-strip)**

### Engineering Guides & Practical Reference Pages

- **[Physics LaTeX Checker Guide](https://yibai2175-ai.github.io/physics-latex-checker/)** — deterministic LaTeX symbol-drift linting & SymPy residual zeroing (`||R|| = 0`).
- **[Python Physics Animations Guide](https://yibai2175-ai.github.io/python-physics-animations/)** — zero-TeXLive 1080p rendering with Computer Modern `mathtext`, neon bloom & `ffmpeg` piping.
- **[Spring 2027 STEM Lecture Kit](https://yibai2175-ai.github.io/spring-2027-stem-lecture-kit/)** — faculty & TA course-prep workflow combining 24-model `/lab v6.5`, Packs 01–06, and **All-Access Bundle `v6.5` (Packs 01–06)** (`$135 → $45 w/ BUNDLE45`, `67% OFF`, reg. `$59`).
- **Dev.to Deep-Dives:**
  - [1080p Physics Animations in Pure Python Without TeXLive](https://dev.to/yibai2175/broadcast-grade-physics-animations-in-pure-python-without-texlive-bloom-computer-modern-32p7) · [`docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md`](docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md)
  - [Catching LLM Physics Hallucinations with SymPy Symbolic Residuals](https://dev.to/yibai2175/catching-llm-physics-hallucinations-with-sympy-symbolic-residuals-and-deterministic-latex-linting-3oaa) · [`docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md`](docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md)
  - [Elliptic Curve Group Law and the Hofstadter Butterfly Fractal Spectrum in Pure Python](https://dev.to/yibai2175/elliptic-curve-group-law-and-the-hofstadter-butterfly-fractal-spectrum-in-pure-python-39nn)

---

## Pure-Python Chaos & Attractor `1920x1080` Teasers (`v1.3.0`)

Both standalone scripts run cleanly under `python3 -W error::RuntimeWarning` using only `NumPy` + `Matplotlib` (**zero TeXLive required**) and export `1920x1080` Dark Cinema PNGs to `previews/`.

### 1. [`examples/double_pendulum_chaos.py`](examples/double_pendulum_chaos.py) — Double Pendulum Chaos

Exact Lagrangian twin RK4 integration (`m1 = m2 = 1 kg`, `l1 = l2 = 1 m`, `theta1 = 122 deg`, `theta2 = 120 deg`, `dtheta0 = 1e-4 rad`, `dt = 0.002 s`) with real-space glow trails, Lyapunov divergence curve, and energy-drift telemetry (`max |dE / E0| ~ 1.6e-7`).

![Double Pendulum Chaos 1920x1080 Preview](previews/double_pendulum_chaos_1920x1080.png)

### 2. [`examples/lorenz_strange_attractor.py`](examples/lorenz_strange_attractor.py) — Lorenz Strange Attractor

3D twin RK4 Lorenz '63 wings (`sigma = 10`, `rho = 28`, `beta = 8/3`, `dx0 = 1e-5`, `dt = 0.005`), convective fixed points `C+/-`, exponential divergence curve, and lobe-switching `x(t)` time series.

![Lorenz Strange Attractor 1920x1080 Preview](previews/lorenz_strange_attractor_1920x1080.png)

---

## `v1.2.0` Pure-Python `1920x1080` Teasers

### 1. [`examples/05_hofstadter_butterfly_teaser.py`](examples/05_hofstadter_butterfly_teaser.py) — Hofstadter Butterfly Fractal Spectrum

Exact Hermitian diagonalization of Harper's equation for **397 coprime rational fluxes** (`q <= 36`), paired with the 2D tight-binding Brillouin zone dispersion and the 3 magnetic Bloch sub-bands at `alpha = 1/3`.

![Hofstadter Butterfly Preview](assets/hofstadter_butterfly_preview.png)

### 2. [`examples/06_elliptic_curve_group_law_teaser.py`](examples/06_elliptic_curve_group_law_teaser.py) — Elliptic Curve Group Law & `E(F_67)`

Chord-and-reflect addition and tangent doubling on `y^2 = x^3 - 3x + 3`, paired with exact finite-field scalar multiplication over `E(F_67): y^2 == x^3 + 2x + 3`.

![Elliptic Curve Group Law Preview](assets/elliptic_curve_preview.png)

---

## Free Runnable Sample: Damped Driven Duffing Phase Portrait & Resonance

[`examples/teaser_harmonic_phase.py`](examples/teaser_harmonic_phase.py) runs a pure-NumPy RK4 chirp integration comparing a **hardening Duffing oscillator** against a linear Lorentzian reference, overlaid on closed-form **Harmonic Balance** bistable resonance branches.

![Harmonic Phase Teaser](assets/teaser_harmonic_phase_preview.png)

### Quickstart & Smoke Tests (Zero TeXLive Required)

```bash
git clone https://github.com/yibai2175-ai/python-stem-physics-animations
cd python-stem-physics-animations
pip install -r requirements.txt

# Run all 25 deterministic physics, boundary, metadata & repo-integrity tests (zero warnings)
MPLBACKEND=Agg python3 -W error -m unittest discover -s tests -v

# Render the 1920x1080 Dark Cinema teasers (0 RuntimeWarnings)
python3 -W error::RuntimeWarning examples/double_pendulum_chaos.py
python3 -W error::RuntimeWarning examples/lorenz_strange_attractor.py
python3 -W error::RuntimeWarning examples/05_hofstadter_butterfly_teaser.py
python3 -W error::RuntimeWarning examples/06_elliptic_curve_group_law_teaser.py

# Render the Duffing harmonic phase preview, GIF, or MP4
python3 examples/teaser_harmonic_phase.py --preview
python3 examples/teaser_harmonic_phase.py --format gif --fps 18
python3 examples/teaser_harmonic_phase.py --format mp4 --output duffing_phase.mp4
```

---

## 1080p Showreel — Featured Scenes

Watch the full reels on the **[Live 1080p Video Showcase](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)**:

1. **Photonic Time-Reflection** — Wavepacket splitting across a temporal refractive-index boundary (`n1 -> n2`), 2D `(x, t)` worldline cone & `k`-conserving `omega(k)` jump.
2. **2D Brillouin & Hofstadter Butterfly** — Tight-binding Fermi contours alongside a magnetic-flux scan through the fractal spectrum.
3. **Aerodynamic Vortex Lift Dark/Paper Split Wipe** — Potential flow & RK4 Lagrangian tracers around a Joukowsky airfoil.
4. **Quantum Crossover & Live SymPy Residual Audit** — Degenerate Fermi-Dirac / Bose-Einstein crossover with real-time `SymPy` symbolic residual verification (`||R|| = 0`).

![Aerodynamic Vortex Lift Dark Paper Split Wipe](assets/dual_mode_wipe_preview.png)

![Quantum Crossover & Live SymPy Residual Audit](assets/quantum_sympy_audit_preview.png)

---

## Verification Toolchain & Companion MIT Repositories

Flagship STEM verification CLIs (all emit **`--markdown` shields.io PR gates** and ship GitHub Actions `action.yml`):

- **[`physics-latex-referee`](https://github.com/yibai2175-ai/physics-latex-referee)** — 9-check deterministic 3-state (`VERIFIED` / `REFUTED` / `UNDECIDED`) physics LaTeX linter & auto-fixer CLI.
- **[`sympy-physics-verifier`](https://github.com/yibai2175-ai/sympy-physics-verifier)** — symbolic verifier for SI dimensions, 1D SSH winding, Lindblad CPTP & Mohr/Euler buckling.
- **[`stem-animation-qa-cli`](https://github.com/yibai2175-ai/stem-animation-qa-cli)** (`@ebbe3e4`, CI `51859038538`, `46/46`) — 5-module QA CLI for LaTeX mathtext, `16:9`/`9:16` safe zones, audio dBFS & glyph checks.
- **More STEM & LaTeX Repos:** [`visual-algorithms-python`](https://github.com/yibai2175-ai/visual-algorithms-python) · [`arxiv-latex-preflight`](https://github.com/yibai2175-ai/arxiv-latex-preflight) · [`latex-si-units-auditor`](https://github.com/yibai2175-ai/latex-si-units-auditor) · [`bibtex-citation-auditor`](https://github.com/yibai2175-ai/bibtex-citation-auditor)
- **ActionBridge MCP & OAuth 2.1 Repos:** [`actionbridge-mcp`](https://github.com/yibai2175-ai/actionbridge-mcp) · [`mcp-oauth21-starter`](https://github.com/yibai2175-ai/mcp-oauth21-starter) · [`mcp-rfc9728-probe`](https://github.com/yibai2175-ai/mcp-rfc9728-probe) · [`mcp-security-audit`](https://github.com/yibai2175-ai/mcp-security-audit) · [`openapi-to-mcp-ts`](https://github.com/yibai2175-ai/openapi-to-mcp-ts) · [All Open-Source Repos](https://github.com/yibai2175-ai)
- **`30/30` EN/JP Free Browser Tools (`60` localized pages, `135` sitemap routes) & `22` Live `/mcp` Tools (`44` presets, `5,883` tok / `95/100 PASS` — live Cloud Run `actionbridge-mcp-00077-zzk` at `ec59d9c`: `608/608`, `53` suites; GitHub `main` `624a175`: `632/632`, `55` suites, CI `51841799372`):** [EN `/tools/`](https://yibai2175-ai.github.io/tools/) · [&#26085;&#26412;&#35486; `/jp/tools/`](https://yibai2175-ai.github.io/jp/tools/) · [Dogfood Audit](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/playground?tool=audit_mcp_token_budget&preset=dogfood) · [Glama MCP Connector (`TDQS 4.2/5.0`)](https://glama.ai/mcp/connectors/io.github.yibai2175-ai/actionbridge-mcp) (incl. Fresnel & QHO calculator, Physics LaTeX Checker, SI Units Checker, BibTeX Auditor, arXiv Preflight & MCP Readiness Scorecard)

---

## Verified Gumroad Packs & All-Access Bundle

Every Gumroad purchase includes instant automated ZIP delivery through the self-serve **[Order Claim Portal](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim)**:

| Offer | What You Get | Price | Link |
| :--- | :--- | :--- | :--- |
| **Free STEM & MCP Starter Pack (`$0+`)** | Verified Colab sampler, MIT teasers & remote MCP quickstart | **`$0+`** (PWYW) | **[Download Free](https://yibai4.gumroad.com/l/adsbb)** |
| **Pack 01 `v3.0` — STEM Visual Explainer Kit** | 10 dual-theme pure-Python physics & math scenes (`16:9` + `9:16`, Dark & Paper) + Colab | **`$19` w/ `EARLY19`** *(reg. `$29`)* | **[Get Pack 01](https://yibai4.gumroad.com/l/zndgil)** |
| **Pack 02 `v3.0` — AI Physics Referee SymPy Suite** | 8 SymPy verifiers + offline 9-check LaTeX referee + arXiv preflight | **`$24`** one-time | **[Get Pack 02](https://yibai4.gumroad.com/l/lekie)** |
| **Pack 03 `v2.0` — Visual Algorithms & Quantum Wave Suite** | 7 pure-NumPy scripts (64-wave DCT, RANDU FFT, 180° shutter, Bloch, parallax, bokeh, saddle) | **`$14` w/ `ALGO14`** *(reg. `$19`)* | **[Get Pack 03](https://yibai4.gumroad.com/l/nvhfdx)** |
| **Pack 04 `v2.0` — AP/IB/Olympiad Math & Physics Kit** | 6 Spring 2027 `.tex` workbooks, compiled PDFs, rubrics & Python sims | **`$14` w/ `CALC14`** *(reg. `$19`)* | **[Get Pack 04](https://yibai4.gumroad.com/l/evgdqu)** |
| **Pack 05 `v2.0` — Dual-Theme Motion PPTX Pack** | Two 10-slide decks (Ivory + Obsidian, `232` native F5 animations) | **`$9` w/ `DECK9`** *(reg. `$15`)* | **[Get Pack 05](https://yibai4.gumroad.com/l/gngmvv)** |
| **Pack 06 `v6.0` — Production MCP & OAuth 2.1 Server Kit** | 22 Node 22 + Cloudflare Worker OAuth 2.1 MCP templates / 66 tools | **`$19` w/ `MCP19`** *(reg. `$29`)* | **[Get Pack 06](https://yibai4.gumroad.com/l/wzhtph)** |
| **All-Access Bundle `v6.5` (Packs 01–06)** | Packs 01–06: all STEM suites + Pack 06 `v6.0` MCP templates (`$135` individual value) | **`$45` w/ `BUNDLE45`** *(`67% OFF`, reg. `$59`)* | **[Get All-Access Bundle `v6.5`](https://yibai4.gumroad.com/l/hrtmnw)** |
| **48h Done-For-You MCP Migration Sprint** | End-to-end Custom GPT / Gemini Gem -> RFC 9728 OAuth 2.1 MCP migration | **`$149`** fixed | **[Book Sprint](https://yibai4.gumroad.com/l/tzjabr)** |

---

## License & Support

- **Free Teasers, Engineering Guides & Repo Templates:** MIT License ([`LICENSE`](LICENSE))
- **Studio:** **Yibai Studio** · **ActionBridge Labs** (`yibai2175@gmail.com`) · [Dev.to](https://dev.to/yibai2175)
