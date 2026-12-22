# Pure-Python STEM Physics & Math Animations

[![CI](https://github.com/yibai2175-ai/python-stem-physics-animations/actions/workflows/ci.yml/badge.svg)](https://github.com/yibai2175-ai/python-stem-physics-animations/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Equation-accurate **1080p scientific animations** (`16:9` widescreen & `9:16` Shorts/Reels) and **SymPy symbolic physics verification** suites by **Yibai Studio** — built in pure Python (`NumPy`, `SciPy`, `Matplotlib`, `SymPy`, `Pillow`) with **zero LaTeX / TeXLive installation required**.

- **Interactive 16-Model 60fps Sandbox (`v4.5`) & LaTeX Drift Linter:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab
- **1080p Broadcast Video Showcase:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase
- **Instant Order Claim & Custom Brief Portal:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim
- **Contact & Custom Commissions:** `yibai2175@gmail.com` (**Yibai Studio** · **ActionBridge Labs**)
- **Ecosystem:** **10 MIT open-source repos** · **16-model `/lab v4.5`** · **Free Starter `v3.0`** · **Pack 01 `v2.0` (`EARLY19`)** · **Mega-Bundle `v4.0` (`BUNDLE45`)**

![STEM Physics Preview](assets/stem_physics_preview.gif)

---

## Visual Preview & Case Study

![Broadcast-Grade Physics Animations in Pure Python Without TeXLive](https://yibai2175-ai.github.io/assets/devto/fig_5306140.png)

![Elliptic Curve Group Law and Hofstadter Butterfly Fractal Spectrum in Pure Python](https://yibai2175-ai.github.io/assets/devto/fig_5331726.png)

> **See this verification & visual pipeline in production:** [SymPy-Verified STEM Physics Explainer Reel Case Study](https://yibai2175-ai.github.io/case-studies/stem-physics-explainer-reel/)

---

## Live 16-Model Interactive Lab (`/lab v4.5`) & SEO Guides

Experiment live at 60fps in **Dark Cinema ↔ Lecture Paper**, export free `1080p` PNGs / `5s` WebM clips, and jump straight into any model:

- **Double Pendulum Chaos (RK4 Twin Divergence):** [`/lab?model=double_pendulum`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=double_pendulum)
- **Lorenz Strange Attractor (3D Butterfly Wings):** [`/lab?model=lorenz_attractor`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=lorenz_attractor)
- **Schwarzschild Black Hole Lensing (`v4.5`):** [`/lab?model=black_hole_lensing`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=black_hole_lensing)
- **Coupled Oscillators & Normal Modes (`v4.5`):** [`/lab?model=coupled_oscillators`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=coupled_oscillators)
- **Hofstadter Butterfly & Harper Spectrum:** [`/lab?model=hofstadter`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=hofstadter)
- **Elliptic Curve Group Law & Discrete Log:** [`/lab?model=ecc`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=ecc)
- **Full 16-Model Lab (+ Fourier Epicycles, Double-Slit Interference, Mohr's Circle, Neural Saddle, Photonic Time-Reflection, Joukowsky Airfoil, Conic Chords, 8×8 DCT, Bloch Sphere, SSH Winding):** [`/lab`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab)

### Engineering Guides & Practical Reference Pages

- **[Physics LaTeX Checker Guide](https://yibai2175-ai.github.io/physics-latex-checker/)** — deterministic LaTeX symbol-drift linting & SymPy residual zeroing (`||R|| = 0`).
- **[Python Physics Animations Guide](https://yibai2175-ai.github.io/python-physics-animations/)** — zero-TeXLive 1080p rendering with Computer Modern `mathtext`, neon bloom & `ffmpeg` piping.
- **[Spring 2027 STEM Lecture Kit](https://yibai2175-ai.github.io/spring-2027-stem-lecture-kit/)** — faculty & TA course-prep workflow combining the 16-model `/lab v4.5`, Packs 01–05 (`v2.0`), Mega-Bundle `v4.0`, and custom lecture reels.
- **Dev.to Deep-Dives:**
  - [Broadcast-Grade Physics Animations in Pure Python Without TeXLive](https://dev.to/yibai2175/broadcast-grade-physics-animations-in-pure-python-without-texlive-bloom-computer-modern-32p7) · [`docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md`](docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md)
  - [Catching LLM Physics Hallucinations with SymPy Symbolic Residuals](https://dev.to/yibai2175/catching-llm-physics-hallucinations-with-sympy-symbolic-residuals-and-deterministic-latex-linting-3oaa) · [`docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md`](docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md)
  - [Elliptic Curve Group Law and the Hofstadter Butterfly Fractal Spectrum in Pure Python](https://dev.to/yibai2175/elliptic-curve-group-law-and-the-hofstadter-butterfly-fractal-spectrum-in-pure-python-39nn)

---

## New in `v1.3.0` — Two MIT Pure-Python Chaos & Attractor `1920×1080` Teasers

Both standalone scripts run cleanly under `python3 -W error::RuntimeWarning` using only `NumPy` + `Matplotlib` (**zero TeXLive required**) and export crisp `1920×1080` Dark Cinema PNGs directly to `previews/`.

### 1. [`examples/double_pendulum_chaos.py`](examples/double_pendulum_chaos.py) — Double Pendulum Chaos

Exact Lagrangian twin RK4 integration ($m_1 = m_2 = 1\,\mathrm{kg}$, $l_1 = l_2 = 1\,\mathrm{m}$, $\theta_1(0) = 122^\circ$, $\theta_2(0) = 120^\circ$, $\Delta\theta_0 = 10^{-4}\,\mathrm{rad}$, $\Delta t = 0.002\,\mathrm{s}$) with real-space bob-2 glow trails, phase-space Lyapunov divergence curve ($\lambda_1 \approx 1.64\,\mathrm{s}^{-1}$), and relative energy-drift telemetry ($\max |\Delta E / E_0| \approx 1.6 \times 10^{-7}$).

![Double Pendulum Chaos 1920x1080 Preview](https://raw.githubusercontent.com/yibai2175-ai/python-stem-physics-animations/main/previews/double_pendulum_chaos_1920x1080.png)

### 2. [`examples/lorenz_strange_attractor.py`](examples/lorenz_strange_attractor.py) — Lorenz Strange Attractor

3D twin RK4 Lorenz '63 wings ($\sigma = 10$, $\rho = 28$, $\beta = 8/3$, $\Delta x_0 = 10^{-5}$, $\Delta t = 0.005$, $t \in [0, 32]$), equilibria $C_\pm$, exponential butterfly separation curve ($\lambda_1 \approx 0.88$ vs. theoretical $0.906$), and lobe-switching $x(t)$ time series highlighting the predictability horizon.

![Lorenz Strange Attractor 1920x1080 Preview](https://raw.githubusercontent.com/yibai2175-ai/python-stem-physics-animations/main/previews/lorenz_strange_attractor_1920x1080.png)

---

## `v1.2.0` — Two MIT Pure-Python `1920×1080` Teasers

Both scripts run cleanly under `python3 -W error::RuntimeWarning` using only `NumPy` + `Matplotlib` (**zero TeXLive required**).

### 1. [`examples/05_hofstadter_butterfly_teaser.py`](examples/05_hofstadter_butterfly_teaser.py) — Hofstadter Butterfly Fractal Spectrum

Exact Hermitian diagonalization of Harper's equation for all coprime rational fluxes $\alpha = p/q$ ($q \le 36$, **397 coprime fluxes**) using Chambers' band-extrema relation, paired with the 2D tight-binding Brillouin zone dispersion ($\alpha = 0$, $E = 0$ Van Hove diamond saddle) and the 3 magnetic Bloch sub-bands at $\alpha = 1/3$ ($\Sigma C_n = 0$).

![Hofstadter Butterfly Preview](assets/hofstadter_butterfly_preview.png)

### 2. [`examples/06_elliptic_curve_group_law_teaser.py`](examples/06_elliptic_curve_group_law_teaser.py) — Elliptic Curve Group Law & $E(\mathbb{F}_{67})$

Chord-and-reflect addition $P \oplus Q = R$ and tangent doubling $2D$ on $E(\mathbb{R}): y^2 = x^3 - 3x + 3$ ($\Delta = -2160 \neq 0$, curve residuals verified $< 10^{-10}$), paired with exact finite-field scalar multiplication over $E(\mathbb{F}_{67}): y^2 \equiv x^3 + 2x + 3$ illustrating the ECDLP trajectory.

![Elliptic Curve Group Law Preview](assets/elliptic_curve_preview.png)

---

## Free Runnable Sample: Damped Driven Duffing Phase Portrait & Resonance

[`examples/teaser_harmonic_phase.py`](examples/teaser_harmonic_phase.py) runs a pure-NumPy 4th-order Runge-Kutta (`RK4`) chirp integration comparing a **hardening Duffing oscillator** against a linear Lorentzian reference, overlaid on closed-form **Harmonic Balance** bistable resonance branches and fold-over jump dynamics.

![Harmonic Phase Teaser](assets/teaser_harmonic_phase_preview.png)

### Quickstart (Zero TeXLive Required)

```bash
git clone https://github.com/yibai2175-ai/python-stem-physics-animations
cd python-stem-physics-animations
pip install -r requirements.txt

# Render the new v1.3.0 1920x1080 Dark Cinema chaos teasers (0 RuntimeWarnings)
python3 -W error::RuntimeWarning examples/double_pendulum_chaos.py
python3 -W error::RuntimeWarning examples/lorenz_strange_attractor.py

# Render the v1.2.0 1920x1080 Dark Cinema teasers (0 RuntimeWarnings)
python3 -W error::RuntimeWarning examples/05_hofstadter_butterfly_teaser.py
python3 -W error::RuntimeWarning examples/06_elliptic_curve_group_law_teaser.py

# Render the Duffing harmonic phase preview or full animation
python3 examples/teaser_harmonic_phase.py --preview
python3 examples/teaser_harmonic_phase.py --format gif --fps 18
python3 examples/teaser_harmonic_phase.py --format mp4 --output duffing_phase.mp4
```

---

## 1080p Broadcast Showreel — Featured Scenes

Rendered at native `1920×1080` (`30 fps`, pure Python with Computer Modern `mathtext`, zero TeXLive setup) — watch the full reels on the **[Live 1080p Video Showcase](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)**:

1. **Photonic Time-Reflection** — Electric field wavepacket splitting across a temporal refractive-index boundary (`n₁ → n₂`), 2D `(x, t)` worldline cone & `k`-conserving `ω(k)` jump.
2. **2D Brillouin & Hofstadter Butterfly** — Square-lattice tight-binding iso-energy Fermi contours alongside an animated `Φ/Φ₀` magnetic-flux scan through the fractal spectrum.
3. **Aerodynamic Vortex Lift Dark↔Paper Split Wipe** — Potential flow & RK4 Lagrangian tracers around a Joukowsky airfoil rendered with a live diagonal **Dark Cinema ↔ Lecture Paper** wipe.
4. **Quantum Crossover & Live SymPy Residual Audit** — Degenerate Fermi-Dirac / Bose-Einstein crossover coupled with real-time `SymPy` symbolic residual verification (`||R|| = 0`).

![Aerodynamic Vortex Lift Dark↔Paper Split Wipe](assets/dual_mode_wipe_preview.png)

![Quantum Crossover & Live SymPy Residual Audit](assets/quantum_sympy_audit_preview.png)

---

## Complete Yibai Studio & ActionBridge Labs Catalog (All 12 Gumroad SKUs)

Every Gumroad purchase includes instant automated ZIP delivery or custom brief submission through the **[Order Claim Portal](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim)** (verify via Gumroad Sale ID + Checkout Email or License Key).

| # | SKU / Offer | What You Get | Price | Link |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Free STEM & MCP Starter Pack `v3.0`** | 6-scene verified Colab sampler (DCT + Photonics + LaTeX linter), MIT Python teasers & remote MCP quickstart | **`$0+`** (PWYW) | **[Download Free](https://yibai4.gumroad.com/l/adsbb)** |
| 2 | **All-Access STEM Creator Mega-Bundle `v4.0` (Packs 01–05 all `v2.0`)** | Every STEM kit + 4 runnable Google Colab `.ipynb` notebooks in one archive | **`$45` w/ `BUNDLE45`** (reg. `$59`) | **[Get Bundle](https://yibai4.gumroad.com/l/hrtmnw)** |
| 3 | **Pack 01 `v2.0` — STEM Visual Explainer Kit** | 8 dual-theme pure-Python physics & math scenes (`16:9` + `9:16`, Dark & Paper) + Colab `.ipynb` | **`$19` w/ `EARLY19`** (reg. `$29`) | **[Get Pack 01](https://yibai4.gumroad.com/l/zndgil)** |
| 4 | **Pack 02 `v2.0` — AI Physics Referee Cross-Audit & SymPy Suite** | 5 SymPy verifiers (SSH winding, Haldane FHS, Bloch/Lindblad, Mohr/Euler) + offline 9-check LaTeX referee | **`$24`** one-time | **[Get Pack 02](https://yibai4.gumroad.com/l/lekie)** |
| 5 | **Pack 03 `v2.0` — Visual Algorithms & Quantum Wave Suite** | 7 pure-NumPy scripts (64-wave DCT, PRNG FFT, 180° shutter, Bloch, 2.5D parallax, bokeh PSF, saddle escape) | **`$14` w/ `ALGO14`** (reg. `$19`) | **[Get Pack 03](https://yibai4.gumroad.com/l/nvhfdx)** |
| 6 | **Pack 04 `v2.0` — AP/IB/Olympiad Math & Physics LaTeX + Python Kit** | 6 editable `.tex` workbooks, compiled PDFs, 60-pt rubric, Python sims + Colab | **`$14` w/ `CALC14`** (reg. `$19`) | **[Get Pack 04](https://yibai4.gumroad.com/l/evgdqu)** |
| 7 | **Pack 05 `v2.0` — Dual-Theme Animated PPTX Motion Pack** | Two 10-slide `16:9` native decks (Ivory + Obsidian, 100+ F5 animations/deck, `232` total) | **`$9` w/ `DECK9`** (reg. `$15`) | **[Get Pack 05](https://yibai4.gumroad.com/l/gngmvv)** |
| 8 | **Pack 06 `v4.0` — 16 Production MCP OAuth 2.1 Templates** | 16 working Node 22 + Cloudflare Worker OAuth 2.1 PKCE MCP server templates / 48 tools | **`$19` w/ `MCP19`** (reg. `$29`) | **[Get Pack 06](https://yibai4.gumroad.com/l/wzhtph)** |
| 9 | **ActionBridge Pass (9-File `.ZIP`)** | Node 22 OAuth 2.1 PKCE server, Cloudflare Worker, `SKILL.md`, Cursor config + 1 BYOK portal | **`$29`** one-time | **[Get Pass](https://yibai4.gumroad.com/l/axmezq)** |
| 10 | **Hosted Remote MCP Pro** | 10 live Streamable HTTP `/mcp/:slug` endpoints + 10 zero-key BYOK client portals | **`$19/mo`** | **[Subscribe Pro](https://yibai4.gumroad.com/l/yjrbd)** |
| 11 | **48h Done-For-You MCP Migration Sprint** | End-to-end migration of your Custom GPT or Gemini Gem + OpenAPI spec to OAuth 2.1 MCP | **`$149`** fixed | **[Book Sprint](https://yibai4.gumroad.com/l/tzjabr)** |
| 12 | **48h Custom 1080p STEM Animation Commission** | Bespoke equation-verified 1080p MP4 reel (`16:9` and/or `9:16`, Dark or Paper) | **`$79` / `$149`** | **[Commission Reel](https://yibai4.gumroad.com/l/kodakm)** |

---

## Companion Repositories (All 10 MIT Open-Source Repos) & Tutorials

- **STEM & Symbolic Verification (4 MIT Repos):**
  - [`yibai2175-ai/python-stem-physics-animations`](https://github.com/yibai2175-ai/python-stem-physics-animations) — this repo (zero-TeXLive physics & chaos teasers)
  - [`yibai2175-ai/visual-algorithms-python`](https://github.com/yibai2175-ai/visual-algorithms-python) — Fourier epicycles, double-slit waves, 8×8 DCT, thin-lens bokeh & saddle escape
  - [`yibai2175-ai/physics-latex-referee`](https://github.com/yibai2175-ai/physics-latex-referee) — 9-check deterministic physics LaTeX linter & auto-fixer CLI / GitHub Action
  - [`yibai2175-ai/sympy-physics-verifier`](https://github.com/yibai2175-ai/sympy-physics-verifier) — symbolic SI dimensional, SSH, Lindblad & Mohr/Euler verification suite
- **ActionBridge MCP & Migration Tooling (6 MIT Repos):**
  - [`yibai2175-ai/actionbridge-mcp`](https://github.com/yibai2175-ai/actionbridge-mcp) — offline OpenAPI-to-MCP linter & live remote `/mcp` server
  - [`yibai2175-ai/openapi-to-mcp-ts`](https://github.com/yibai2175-ai/openapi-to-mcp-ts) — OpenAPI 3.0/3.1 → Zod/TypeScript MCP tools CLI & GitHub Action
  - [`yibai2175-ai/mcp-oauth21-starter`](https://github.com/yibai2175-ai/mcp-oauth21-starter) — standalone OAuth 2.1 + RFC 9728 starter (Node 22 + Cloudflare Worker)
  - [`yibai2175-ai/mcp-rfc9728-probe`](https://github.com/yibai2175-ai/mcp-rfc9728-probe) — 10-check RFC 9728 / OAuth 2.1 / CORS compliance probe CLI & GitHub Action
  - [`yibai2175-ai/mcp-security-audit`](https://github.com/yibai2175-ai/mcp-security-audit) — 10-check MCP tool-poisoning, prompt-injection & SSRF security scanner
  - [`yibai2175-ai/custom-gpt-to-skill-md`](https://github.com/yibai2175-ai/custom-gpt-to-skill-md) — Custom GPT / Gemini Gem → portable `SKILL.md`, `CLAUDE.md` & `.mcp.json`
- **All Engineering Deep-Dives on Dev.to:** https://dev.to/yibai2175

---

## Live 24-Model Interactive Physics Lab & STEM Kits

Explore 24 deterministic, browser-native 60fps physics and math simulations (zero install, dark cinema & lecture paper themes, `1920x1080` PNG & WebM export) alongside our production STEM kits:

| Resource | Link |
| :--- | :--- |
| **Live 24-Model Interactive Physics Lab (`/lab`)** | [actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab) |
| **Live 1080p Showcase (`/showcase`)** | [actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase) |
| **All-Access STEM & MCP Mega-Bundle (Packs 01-06)** | [yibai4.gumroad.com/l/hrtmnw](https://yibai4.gumroad.com/l/hrtmnw) |

---

## License & Support

- **Free Teasers, Engineering Guides & Repo Templates:** MIT License ([`LICENSE`](LICENSE))
- **Studio:** **Yibai Studio** · **ActionBridge Labs** (`yibai2175@gmail.com`)
- **Interactive Lab (`v4.5`):** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab
- **Live 1080p Showcase:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase
