# AGENTS.md - python-stem-physics-animations

## 1. Architecture & Key Paths
- `examples/`: Standalone 1080p physics & math scripts (`double_pendulum_chaos.py`, `lorenz_strange_attractor.py`, `05_hofstadter_butterfly_teaser.py`, `06_elliptic_curve_group_law_teaser.py`, `teaser_harmonic_phase.py`).
- `tests/test_smoke.py`: Deterministic physics-invariant, AST, README link, and hygiene tests.
- `docs/guides/`: Deep-dive technical guides; `assets/` & `previews/`: Rendered PNG/GIF visual assets.
- `requirements.txt` & `.github/workflows/ci.yml`: Runtime dependencies and Python 3.11-3.13 CI matrix.

## 2. Verification Commands
- Install minimal CI deps: `python3 -m pip install numpy matplotlib` (full: `pip install -r requirements.txt`).
- Run test suite (zero warnings): `MPLBACKEND=Agg python3 -W error::RuntimeWarning -m unittest discover -s tests -v`
- Render smoke check: `MPLBACKEND=Agg python3 -W error::RuntimeWarning examples/double_pendulum_chaos.py`

## 3. Non-Negotiable Invariants
- **Zero TeXLive / LaTeX dependency**: All equations render via Matplotlib `mathtext` in pure Python; CI tests require only `numpy` and `matplotlib`.
- **Numerical determinism & strict warnings**: Keep RK4 energy conservation, Lorenz divergence/symmetry, Harper eigenvalue bounds, and elliptic-curve axioms deterministic under `-W error::RuntimeWarning`.
- **Repo integrity**: Keep all relative `README.md` links valid and keep text files free of raw CJK characters and secrets (`tests/test_smoke.py` enforces this).
- **Commercial copy & public OPSEC**: Never reintroduce retired recurring subscription pricing wording; never commit internal Drive IDs, private emails/drafts, local machine paths, or personal identifying info.
