# Pure-Python STEM Physics & Math Animations

Equation-accurate **1080p scientific animations** (`16:9` widescreen & `9:16` Shorts/Reels) and **SymPy symbolic physics verification** suites by **Yibai Studio** — built in pure Python (`NumPy`, `SciPy`, `Matplotlib`, `SymPy`, `Pillow`) with **zero LaTeX / TeXLive installation required**.

- **Interactive 10-Model 60fps Sandbox & LaTeX Drift Linter:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab
- **1080p Broadcast Video Showcase:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase
- **Instant Order Claim & Custom Brief Portal:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/claim
- **Contact & Custom Commissions:** `yibai2175@gmail.com` (**Yibai Studio** · **ActionBridge Labs**)

![STEM Physics Preview](assets/stem_physics_preview.gif)

---

## Live 10-Model Interactive Lab (`/lab`) & SEO Guides

Experiment live at 60fps in **Dark Cinema ↔ Lecture Paper**, export free `1080p` PNGs / `5s` WebM clips, and jump straight into any model:

- **Hofstadter Butterfly & Harper Spectrum:** [`/lab?model=hofstadter`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=hofstadter)
- **Elliptic Curve Group Law & Discrete Log:** [`/lab?model=ecc`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=ecc)
- **Mohr's Circle & Euler Column Buckling:** [`/lab?model=mohr`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=mohr)
- **Neural Saddle Escape (SGD vs. Momentum):** [`/lab?model=saddle`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab?model=saddle)
- **Full 10-Model Lab (+ Photonic Time-Reflection, Joukowsky Airfoil, Conic Chords, 8×8 DCT, Bloch Sphere, SSH Winding):** [`/lab`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab)

### Engineering Guides & Practical Reference Pages

- **[Physics LaTeX Checker Guide](https://yibai2175-ai.github.io/physics-latex-checker/)** — deterministic LaTeX symbol-drift linting & SymPy residual zeroing (`||R|| = 0`).
- **[Python Physics Animations Guide](https://yibai2175-ai.github.io/python-physics-animations/)** — zero-TeXLive 1080p rendering with Computer Modern `mathtext`, neon bloom & `ffmpeg` piping.
- **[Spring 2027 STEM Lecture Kit](https://yibai2175-ai.github.io/spring-2027-stem-lecture-kit/)** — faculty & TA course-prep workflow combining the 10-model `/lab`, Packs 01–05, and custom lecture reels.
- **Dev.to Deep-Dives:**
  - [Broadcast-Grade Physics Animations in Pure Python Without TeXLive](https://dev.to/yibai2175/broadcast-grade-physics-animations-in-pure-python-without-texlive-bloom-computer-modern-32p7) · [`docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md`](docs/guides/02_broadcast_physics_animations_in_pure_python_without_texlive.md)
  - [Catching LLM Physics Hallucinations with SymPy Symbolic Residuals](https://dev.to/yibai2175/catching-llm-physics-hallucinations-with-sympy-symbolic-residuals-and-deterministic-latex-linting-3oaa) · [`docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md`](docs/guides/03_catching_llm_physics_hallucinations_with_sympy_symbolic_residuals.md)
  - [Elliptic Curve Group Law and the Hofstadter Butterfly Fractal Spectrum in Pure Python](https://dev.to/yibai2175/elliptic-curve-group-law-and-the-hofstadter-butterfly-fractal-spectrum-in-pure-python-39nn)

---

## New in `v1.2.0` — Two MIT Pure-Python `1920×1080` Teasers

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

# Render the new 1920x1080 Dark Cinema teasers (0 RuntimeWarnings)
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
| 1 | **Free STEM & MCP Starter Pack** | Verified Colab sampler (DCT + Photonics + LaTeX linter), 2 MIT Python teasers & remote MCP quickstart | **`$0+`** (PWYW) | **[Download Free](https://yibai4.gumroad.com/l/adsbb)** |
| 2 | **All-Access STEM Creator Mega-Bundle (Packs 01–05)** | Every STEM kit + 4 runnable Google Colab `.ipynb` notebooks (58% off individual packs) | **`$45` w/ `BUNDLE45`** (reg. `$59`) | **[Get Bundle](https://yibai4.gumroad.com/l/hrtmnw)** |
| 3 | **Pack 01 — STEM Visual Explainer Kit v1.0** | 5 full parametric physics & math scenes (`16:9` + `9:16`, Dark & Paper) + Colab `.ipynb` | **`$19` w/ `EARLY19`** (reg. `$29`) | **[Get Pack 01](https://yibai4.gumroad.com/l/zndgil)** |
| 4 | **Pack 02 — AI Physics Referee Cross-Audit & SymPy Suite** | 1D SSH winding, Haldane FHS Chern number, LaTeX symbol linter, SOP + Colab `.ipynb` | **`$24`** one-time | **[Get Pack 02](https://yibai4.gumroad.com/l/lekie)** |
| 5 | **Pack 03 — Visual Algorithms & Quantum Wave Suite** | 5 scripts (64-wave DCT, RANDU/Xoshiro FFT, 180° shutter, Bloch phasors, 2.5D bokeh) + Colab | **`$14` w/ `ALGO14`** (reg. `$19`) | **[Get Pack 03](https://yibai4.gumroad.com/l/nvhfdx)** |
| 6 | **Pack 04 — AP/IB/Olympiad Math & Physics LaTeX + Python Kit** | 4 classroom-ready `.tex` workbooks, compiled PDFs, 60-pt rubric, Python sims + Colab | **`$14` w/ `CALC14`** (reg. `$19`) | **[Get Pack 04](https://yibai4.gumroad.com/l/evgdqu)** |
| 7 | **Pack 05 — 72-Animation Dual-Theme PPTX Motion Pack** | Two 8-slide `16:9` native decks (Ivory Editorial + Obsidian Neon, 90 F5 effects/deck) | **`$9` w/ `DECK9`** (reg. `$15`) | **[Get Pack 05](https://yibai4.gumroad.com/l/gngmvv)** |
| 8 | **Pack 06 v2.0 — 8 Production MCP OAuth 2.1 Templates** | 8 working Node 22 + Cloudflare Worker OAuth 2.1 PKCE MCP server templates | **`$19` w/ `MCP19`** (reg. `$29`) | **[Get Pack 06](https://yibai4.gumroad.com/l/wzhtph)** |
| 9 | **ActionBridge Pass (9-File `.ZIP`)** | Node 22 OAuth 2.1 PKCE server, Cloudflare Worker, `SKILL.md`, Cursor config + 1 BYOK portal | **`$29`** one-time | **[Get Pass](https://yibai4.gumroad.com/l/axmezq)** |
| 10 | **Hosted Remote MCP Pro** | 10 live Streamable HTTP `/mcp/:slug` endpoints + 10 zero-key BYOK client portals | **`$19/mo`** | **[Subscribe Pro](https://yibai4.gumroad.com/l/yjrbd)** |
| 11 | **48h Done-For-You MCP Migration Sprint** | End-to-end migration of your Custom GPT or Gemini Gem + OpenAPI spec to OAuth 2.1 MCP | **`$149`** fixed | **[Book Sprint](https://yibai4.gumroad.com/l/tzjabr)** |
| 12 | **48h Custom 1080p STEM Animation Commission** | Bespoke equation-verified 1080p MP4 reel (`16:9` and/or `9:16`, Dark or Paper) | **`$79` / `$149`** | **[Commission Reel](https://yibai4.gumroad.com/l/kodakm)** |

---

## Companion Repositories & Tutorials

- **Visual Algorithms, Thin-Lens Bokeh & Saddle Momentum Teasers:** [`yibai2175-ai/visual-algorithms-python`](https://github.com/yibai2175-ai/visual-algorithms-python)
- **ActionBridge MCP Linter, Interactive Lab & OAuth 2.1 Migration Workbench:** [`yibai2175-ai/actionbridge-mcp`](https://github.com/yibai2175-ai/actionbridge-mcp)
- **All Engineering Deep-Dives on Dev.to:** https://dev.to/yibai2175

---

## License & Support

- **Free Teasers, Engineering Guides & Repo Templates:** MIT License ([`LICENSE`](LICENSE))
- **Studio:** **Yibai Studio** · **ActionBridge Labs** (`yibai2175@gmail.com`)
- **Interactive Lab:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab
- **Live 1080p Showcase:** https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase
