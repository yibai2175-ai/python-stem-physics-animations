---
title: "Catching LLM Physics Hallucinations with SymPy Symbolic Residuals and Deterministic LaTeX Linting"
description: "How to eliminate factor-of-2 errors, broken topological gauge invariants, normalization mistakes, and LaTeX symbol drift in AI-assisted theoretical physics and STEM curricula using SymPy residual zeroing."
tags: python, sympy, physics, latex
---

# Catching LLM Physics Hallucinations with SymPy Symbolic Residuals and Deterministic LaTeX Linting

Large language models are fluent at typesetting convincing LaTeX derivations—and notoriously unreliable at keeping signs, factors of $2\pi$, boundary conditions, and variable symbols consistent from Equation (1) to Equation (12).

Worse, using a second LLM as an "AI referee" fails on the exact subtle bugs that break theoretical physics papers and university problem sets:

- **Topological sign & gauge slips:** Dropping the sign or $2\pi$ factor in a Su-Schrieffer-Heeger (SSH) winding number or computing a non-gauge-invariant Berry phase on a coarse grid.
- **Normalization & constant drift:** Losing a $(m / 2\pi k_B T)^{3/2}$ prefactor in 3D Maxwell-Boltzmann speed distributions or misstating the Fermi-Dirac derivative at $\varepsilon = \mu$.
- **Silent LaTeX symbol drift:** Switching between $\vec{k}$ and $\mathbf{k}$ mid-derivation, referencing an undefined `\eqref{eq:berry}`, leaving italic `dk` inside integrals, or unbalancing `\left(` and `\right)`.

At **Yibai Studio**, we replace probabilistic "LLM-as-judge" checks with a **100% deterministic, zero-GenAI 3-Gate Verification Pipeline**:

```text
  LLM-Drafted LaTeX + Model Claims
                 |
                 v
+----------------------------------------------------+
| Gate 1: Deterministic LaTeX Symbol-Drift Linter    | -> Undefined \ref, \vec vs \mathbf, italic dx, \left/\right
+----------------------------------------------------+
                 |
                 v
+----------------------------------------------------+
| Gate 2: SymPy Exact Symbolic Residual Zeroing      | -> Assert ||R|| == 0 (Chiral symmetry, dispersion, norm)
+----------------------------------------------------+
                 |
                 v
+----------------------------------------------------+
| Gate 3: Gauge-Invariant Numerical Cross-Audit      | -> Winding number W in {0,1}, FHS plaquette Chern C
+----------------------------------------------------+
```

You can try our browser-based 8-check LaTeX drift linter right now in the **[Interactive Physics & Equation Lab](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab)**, watch the real-time SymPy audit terminal rendered inside our 1080p physics reel on **[`/showcase`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)**, or explore our open-source physics toolkit at **[`yibai2175-ai/python-stem-physics-animations`](https://github.com/yibai2175-ai/python-stem-physics-animations)**.

---

## Gate 1: Deterministic LaTeX Symbol-Drift & Structure Linting

Before calling a computer algebra system, run a fast regex and structural parser over your `.tex` manuscript or LLM response. A single mixed vector notation (`\vec{k}` in the Hamiltonian paired with `\mathbf{k}` in the Brillouin-zone integral) or broken `\eqref{}` is often the first symptom of a stitched hallucination.

Here is a compact, deterministic LaTeX physics linter in pure Python:

```python
import re

def lint_physics_latex(tex: str) -> dict:
    """Catch missing equation labels, mixed vector styles, italic differentials, and delimiter leaks."""
    labels = set(re.findall(r"\\label\{([^}]+)\}", tex))
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex))
    vec_tokens = re.findall(r"\\vec\{([a-zA-Z]+)\}", tex)
    mathbf_tokens = re.findall(r"\\mathbf\{([a-zA-Z]+)\}", tex)

    mixed_vectors = sorted(set(vec_tokens) & set(mathbf_tokens))
    italic_diffs = re.findall(r"\\int[^\n$]*?\b(d[xtvk])\b", tex)
    unbalanced_lr = len(re.findall(r"\\left\b", tex)) != len(re.findall(r"\\right\b", tex))

    return {
        "missing_refs": sorted(refs - labels),
        "mixed_vector_symbols": mixed_vectors,
        "italic_differentials": italic_diffs,
        "unbalanced_left_right": unbalanced_lr,
        "clean": not (refs - labels) and not mixed_vectors and not italic_diffs and not unbalanced_lr,
    }
```

In our full **[Interactive Lab (`/lab`)](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab)** audit engine, we extend this to 8 checks covering unbalanced `$...$` / `\begin{...}` environments, missing `\label{eq:...}` tags on numbered equations, two-column APS/PRB overflow token length, and dropped physical constants (`\hbar`, $k_B$, $c$).

---

## Gate 2: SymPy Symbolic Residual Zeroing (`||R|| = 0`)

Never ask an LLM "is this derivation right?" Instead, translate each claimed physics identity into a **symbolic residual expression** $R = \text{LHS} - \text{RHS}$ in `SymPy` and assert `sp.simplify(R) == 0`.

### Case A: 1D Su-Schrieffer-Heeger (SSH) Hamiltonian & Chiral Symmetry

For the 1D SSH model with intracell hopping $v$ and intercell hopping $w$, the Bloch Hamiltonian is:

$$
H(k) = \begin{pmatrix} 0 & v + w e^{-ik} \\ v + w e^{ik} & 0 \end{pmatrix}
$$

Two invariants must hold identically for every real $k$ and positive $v, w$:
1. **Chiral symmetry:** $\sigma_z H(k) \sigma_z + H(k) = 0_{2 \times 2}$
2. **Exact dispersion relation:** $E(k)^2 - \left(v^2 + w^2 + 2vw \cos k\right) = 0$

If an LLM drops a minus sign in $e^{\pm ik}$ or introduces an unphysical diagonal mass term $m \sigma_z$, the chiral residual immediately catches it.

### Case B: Statistical Physics Normalization & Speed Hierarchy

When LLMs synthesize kinetic theory or quantum statistics derivations, they frequently drop powers of $\pi$ or $k_B T$. SymPy's symbolic integrator proves all three identities directly from the Gaussian integral $\Gamma(3/2)$:

1. **3D Maxwell-Boltzmann normalization:** $\int_0^\infty f_{\mathrm{MB}}(v)\,\mathrm{d}v - 1 = 0$
2. **Exact speed hierarchy ratios:** $v_p : \langle v \rangle : v_{\mathrm{rms}} = 1 : \frac{2}{\sqrt{\pi}} : \sqrt{\frac{3}{2}}$
3. **Fermi-Dirac slope at $\varepsilon = \mu$:** $\left.\frac{\partial n_{\mathrm{FD}}}{\partial \varepsilon}\right|_{\varepsilon=\mu} + \frac{1}{4 k_B T} = 0$

---

## Gate 3: Gauge-Invariant Numerical Cross-Audit (SSH Winding & Haldane Chern Number)

Symbolic algebra alone is not enough when an author or model switches to numerical Brillouin-zone integration. Naive numerical Berry-phase loops often blow up because eigenvectors returned by `np.linalg.eigh()` carry arbitrary frame-to-frame complex phases $e^{i\theta(k)}$.

For 1D chiral systems like SSH, unwrap the off-diagonal phase $\arg(v + w e^{-ik})$ across $k \in [0, 2\pi)$ to verify $W = 0$ ($v > w$) vs. $W = 1$ ($v < w$).

For 2D Chern insulators like the **Haldane Honeycomb Model**, use the **Fukui-Hatsugai-Suzuki (FHS) plaquette link product** on a discretized reciprocal torus:

$$
U_1(\mathbf{k}) = \langle u_{\mathbf{k}} | u_{\mathbf{k}+\Delta k_1} \rangle, \qquad C = \frac{1}{2\pi} \sum_{\mathbf{k}} \arg\!\left( U_1(\mathbf{k})\, U_2(\mathbf{k}+\Delta k_1)\, U_1(\mathbf{k}+\Delta k_2)^*\, U_2(\mathbf{k})^* \right)
$$

Because every ket appears paired with its bra inside each plaquette loop, arbitrary local $U(1)$ gauge phases cancel identically, yielding exact integer Chern quantization ($C \in \{-1, 0, +1\}$) even on a modest $25 \times 25$ mesh!

---

## Complete Runnable Audit Script (SymPy + NumPy + LaTeX Linter)

Save the script below as `physics_referee_audit.py` and run it with Python 3.12 (`pip install sympy numpy`). It executes all three verification gates end to end and prints exact zero residuals:

```python
# physics_referee_audit.py
import re
import numpy as np
import sympy as sp

def verify_ssh_and_statmech_residuals() -> None:
    # 1. 1D Su-Schrieffer-Heeger (SSH) Chiral Symmetry & Dispersion
    k, v, w = sp.symbols("k v w", real=True, positive=True)
    H_ssh = sp.Matrix([
        [0, v + w * sp.exp(-sp.I * k)],
        [v + w * sp.exp(sp.I * k), 0],
    ])
    sigma_z = sp.Matrix([[1, 0], [0, -1]])
    chiral_residual = sp.simplify(sigma_z * H_ssh * sigma_z + H_ssh)
    assert chiral_residual == sp.zeros(2, 2), f"Chiral symmetry broken: {chiral_residual}"

    eig0 = list(H_ssh.eigenvals().keys())[0]
    disp_residual = sp.simplify(sp.expand(eig0**2).rewrite(sp.cos) - (v**2 + w**2 + 2*v*w*sp.cos(k)))
    assert disp_residual == 0, f"Dispersion residual nonzero: {disp_residual}"

    # 2. 3D Maxwell-Boltzmann Normalization & Speed Hierarchy
    vel, mass, kB, temp = sp.symbols("v m k_B T", positive=True)
    f_mb = (
        4 * sp.pi
        * (mass / (2 * sp.pi * kB * temp)) ** sp.Rational(3, 2)
        * vel**2
        * sp.exp(-mass * vel**2 / (2 * kB * temp))
    )
    norm_res = sp.simplify(sp.integrate(f_mb, (vel, 0, sp.oo)) - 1)
    assert norm_res == 0, f"MB normalization residual nonzero: {norm_res}"

    vp = sp.solve(sp.Eq(sp.diff(f_mb, vel), 0), vel)[0]
    v_mean = sp.simplify(sp.integrate(vel * f_mb, (vel, 0, sp.oo)))
    v_rms = sp.simplify(sp.sqrt(sp.integrate(vel**2 * f_mb, (vel, 0, sp.oo))))
    assert sp.simplify(v_mean / vp - 2 / sp.sqrt(sp.pi)) == 0
    assert sp.simplify(v_rms / vp - sp.sqrt(sp.Rational(3, 2))) == 0

    # 3. Fermi-Dirac chemical-potential slope residual
    eps, mu = sp.symbols("epsilon mu", real=True)
    n_fd = 1 / (sp.exp((eps - mu) / (kB * temp)) + 1)
    slope_res = sp.simplify(sp.diff(n_fd, eps).subs(eps, mu) + 1 / (4 * kB * temp))
    assert slope_res == 0, f"Fermi-Dirac slope residual nonzero: {slope_res}"

def ssh_winding_number(v_val: float, w_val: float, nk: int = 2000) -> float:
    ks = np.linspace(0.0, 2.0 * np.pi, nk + 1, endpoint=True)
    h_k = v_val + w_val * np.exp(-1j * ks)
    val = float(-np.sum(np.diff(np.unwrap(np.angle(h_k)))) / (2.0 * np.pi))
    return 0.0 if abs(val) < 1e-12 else val

def lint_physics_latex(tex: str) -> dict:
    labels = set(re.findall(r"\\label\{([^}]+)\}", tex))
    refs = set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex))
    vec_tokens = re.findall(r"\\vec\{([a-zA-Z]+)\}", tex)
    mathbf_tokens = re.findall(r"\\mathbf\{([a-zA-Z]+)\}", tex)
    mixed_vectors = sorted(set(vec_tokens) & set(mathbf_tokens))
    italic_diffs = re.findall(r"\\int[^\n$]*?\b(d[xtvk])\b", tex)
    unbalanced_lr = len(re.findall(r"\\left\b", tex)) != len(re.findall(r"\\right\b", tex))
    return {
        "missing_refs": sorted(refs - labels),
        "mixed_vector_symbols": mixed_vectors,
        "italic_differentials": italic_diffs,
        "unbalanced_left_right": unbalanced_lr,
        "clean": not (refs - labels) and not mixed_vectors and not italic_diffs and not unbalanced_lr,
    }

if __name__ == "__main__":
    verify_ssh_and_statmech_residuals()
    w_triv = ssh_winding_number(1.4, 0.8)
    w_topo = ssh_winding_number(0.6, 1.4)
    assert abs(w_triv - 0.0) < 1e-3 and abs(w_topo - 1.0) < 1e-3

    hallucinated_tex = r"""
    \begin{equation}\label{eq:ssh}
      H(\vec{k}) = \mathbf{d}(\mathbf{k}) \cdot \boldsymbol{\sigma}
    \end{equation}
    Integrating $\int_0^{2\pi} \mathcal{A}(k) dk$ from Eq.~\eqref{eq:berry} yields \left( \phi.
    """
    report = lint_physics_latex(hallucinated_tex)
    assert not report["clean"]
    print(f"[PASS] SymPy residuals=0, SSH W_triv={w_triv + 0.0:.3f}, W_topo={w_topo + 0.0:.3f}")
    print("[PASS] Linter caught hallucinations:", report)
```

Execute it:

```bash
python3 physics_referee_audit.py
# [PASS] SymPy residuals=0, SSH W_triv=0.000, W_topo=1.000
# [PASS] Linter caught hallucinations: {'missing_refs': ['eq:berry'], 'mixed_vector_symbols': ['k'], 'italic_differentials': ['dk'], 'unbalanced_left_right': True, 'clean': False}
```

---

## Try the Live LaTeX Audit & Full Verification Suites

Whether you are publishing condensed-matter research or authoring AP/IB Physics and Calculus assessments, deterministic verification pays for itself the very first time it catches a factor-of-2 error before peer review or print:

- **Run the Free 30-Second LaTeX Physics Linter Online:** Paste any manuscript equations into the **[24-Model Interactive Physics & LaTeX Lab (`/lab#lab-featured-strip`)](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/lab#lab-featured-strip)** (with `?model=` permalinks) to run all 8 deterministic checks in your browser.
- **Pack 02 `v3.0` — AI Physics Referee Cross-Audit & SymPy Verification Suite ($24 one-time):** Complete standalone scripts for 1D SSH topological audits, Haldane FHS Chern number phase diagrams, automated LaTeX symbol-consistency linting, high-DPI verification charts, and a multi-model referee SOP on **[Gumroad (`lekie`)](https://yibai4.gumroad.com/l/lekie)**.
- **Pack 04 `v2.0` — AP/IB/Olympiad Calculus & Physics LaTeX + Python Kit ($14 with code `CALC14`):** Ready-to-teach LaTeX workbooks, teacher grading rubrics, and equation-verified Python visualizers (shifted extrema, conic focal chords, coupled block-plank dynamics, planar vector loci) on **[Gumroad (`evgdqu`)](https://yibai4.gumroad.com/l/evgdqu)**.
- **All-Access Bundle `v5.0` (Packs 01–06) (`341` entries / `338` files, `$135 → $45 w/ BUNDLE45`, reg. `$59`):** Complete all-access suite across Packs 01–02 `v3.0`, Packs 03–05 `v2.0` & Pack 06 `v6.0` on **[Gumroad (`hrtmnw`)](https://yibai4.gumroad.com/l/hrtmnw)** and **[`/showcase`](https://actionbridge-mcp-hf3mflzhvq-de.a.run.app/showcase)** (order claim portal at `/claim`).

Have custom physics verification benchmarks or automated grading pipeline requirements? Contact **Yibai Studio** at `yibai2175@gmail.com`.
