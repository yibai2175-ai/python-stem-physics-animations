"""Fast, deterministic smoke and physics invariant tests for python-stem-physics-animations."""

from __future__ import annotations

import ast
import importlib.util
import math
import re
import unittest
from pathlib import Path
from types import ModuleType

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = REPO_ROOT / "examples"

CJK_RE = re.compile(
    r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uac00-\ud7af]"
)
SECRET_RE = re.compile(
    r"(sk-[a-zA-Z0-9_-]{16,}|ghp_[a-zA-Z0-9]{20,}|github_pat_[a-zA-Z0-9_]{20,}"
    r"|AIza[0-9A-Za-z_-]{30,}|xox[baprs]-[0-9A-Za-z-]+|AKIA[0-9A-Z]{16}"
    r"|-----BEG" + r"IN [A-Z0-9 ]*PRIVATE KEY-----)"
)
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def _load_example(filename: str) -> ModuleType:
    path = EXAMPLES_DIR / filename
    spec = importlib.util.spec_from_file_location(f"stem_ex_{path.stem}", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not create module spec for {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


HOFSTADTER = _load_example("05_hofstadter_butterfly_teaser.py")
ELLIPTIC = _load_example("06_elliptic_curve_group_law_teaser.py")
DOUBLE_PENDULUM = _load_example("double_pendulum_chaos.py")
LORENZ = _load_example("lorenz_strange_attractor.py")
HARMONIC = _load_example("teaser_harmonic_phase.py")


class TestRepoIntegrity(unittest.TestCase):
    def test_all_python_files_parse_cleanly(self) -> None:
        py_files = sorted(
            p for p in REPO_ROOT.rglob("*.py")
            if ".git" not in p.parts and "__pycache__" not in p.parts
        )
        self.assertGreaterEqual(len(py_files), 6)
        for path in py_files:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(path))
            self.assertIsInstance(tree, ast.Module)

    def test_no_raw_cjk_or_secrets_in_text_files(self) -> None:
        skip_suffixes = {".png", ".gif", ".jpg", ".jpeg", ".pdf", ".mp4", ".pyc"}
        for path in sorted(REPO_ROOT.rglob("*")):
            if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
                continue
            if path.suffix.lower() in skip_suffixes:
                continue
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(REPO_ROOT)
            self.assertIsNone(CJK_RE.search(text), f"Unexpected CJK characters in {rel}")
            self.assertIsNone(SECRET_RE.search(text), f"Potential secret pattern in {rel}")

    def test_readme_integrity_and_local_links(self) -> None:
        readme = REPO_ROOT / "README.md"
        self.assertTrue(readme.is_file())
        self.assertTrue((REPO_ROOT / "LICENSE").is_file())
        text = readme.read_text(encoding="utf-8")
        self.assertGreater(len(text), 500)
        for raw_target in MD_LINK_RE.findall(text):
            target = raw_target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (REPO_ROOT / target).resolve()
            self.assertTrue(
                resolved.exists(),
                f"Broken relative README link target: {raw_target}",
            )


class TestHofstadterButterfly(unittest.TestCase):
    def test_harper_hamiltonian_bounds_and_symmetry(self) -> None:
        # Flux alpha = 1/1 -> E = 2 (cos kx + cos ky)
        e1 = HOFSTADTER.harper_eigenvalues(1, 1, 0.3, -0.4)
        expected = 2.0 * (math.cos(0.3) + math.cos(-0.4))
        self.assertEqual(e1.shape, (1,))
        self.assertAlmostEqual(float(e1[0]), expected, places=12)

        # Flux alpha = 1/2 -> particle-hole symmetry E == -E[::-1] and zero trace
        e2 = HOFSTADTER.harper_eigenvalues(1, 2, 0.4, 0.25)
        self.assertEqual(e2.shape, (2,))
        np.testing.assert_allclose(e2, -e2[::-1], atol=1e-12)
        self.assertTrue(np.all(np.abs(e2) <= 4.0 + 1e-12))

        # Flux alpha = 2/5 -> 5 sorted real eigenvalues within [-4, 4]
        e5 = HOFSTADTER.harper_eigenvalues(2, 5, 0.7, 0.1)
        self.assertEqual(e5.shape, (5,))
        self.assertTrue(np.all(np.diff(e5) >= -1e-12))
        self.assertTrue(np.all(np.abs(e5) <= 4.0 + 1e-12))

    def test_q3_bloch_bands_are_gapped_and_bounded(self) -> None:
        kx, bands = HOFSTADTER.compute_q3_bloch_bands(n_k=60)
        self.assertEqual(kx.shape, (60,))
        self.assertEqual(bands.shape, (60, 3))
        self.assertTrue(np.all(np.isfinite(bands)))
        self.assertTrue(np.all(np.abs(bands) <= 4.0 + 1e-12))
        # The 3 Harper sub-bands at alpha = 1/3 have strictly open gaps
        self.assertGreater(float(bands[:, 1].min() - bands[:, 0].max()), 0.2)
        self.assertGreater(float(bands[:, 2].min() - bands[:, 1].max()), 0.2)


class TestEllipticCurveGroupLaw(unittest.TestCase):
    def test_real_curve_chord_and_tangent_additions(self) -> None:
        # y^2 = x^3 - x + 1
        a, b = -1.0, 1.0
        p = (0.0, 1.0)
        q = (1.0, 1.0)

        r, neg_r, lam = ELLIPTIC.ec_add_real(p, q, a)
        self.assertAlmostEqual(lam, 0.0, places=12)
        self.assertAlmostEqual(r[0], neg_r[0], places=12)
        self.assertAlmostEqual(r[1], -neg_r[1], places=12)
        self.assertAlmostEqual(r[1] ** 2, r[0] ** 3 + a * r[0] + b, places=12)

        # Doubling 2P
        r2, _, _ = ELLIPTIC.ec_add_real(p, p, a)
        self.assertAlmostEqual(r2[1] ** 2, r2[0] ** 3 + a * r2[0] + b, places=12)

    def test_finite_field_group_axioms(self) -> None:
        # y^2 = x^3 + 2x + 3 over F_17 (discriminant != 0 mod 17)
        a, b, mod = 2, 3, 17
        xs, ys = ELLIPTIC.ec_points_mod(a, b, mod)
        points = [(int(x), int(y)) for x, y in zip(xs, ys)]
        self.assertGreater(len(points), 5)

        point_set = set(points)
        for x, y in points:
            self.assertEqual((y * y) % mod, (x * x * x + a * x + b) % mod)
            # Identity and additive inverse
            self.assertEqual(ELLIPTIC.ec_add_mod((x, y), None, a, mod), (x, y))
            self.assertEqual(ELLIPTIC.ec_add_mod(None, (x, y), a, mod), (x, y))
            inv = (x, (-y) % mod)
            self.assertIsNone(ELLIPTIC.ec_add_mod((x, y), inv, a, mod))

        # Closure, commutativity, and associativity on sample points
        p, q, s = points[0], points[1], points[2]
        pq = ELLIPTIC.ec_add_mod(p, q, a, mod)
        qp = ELLIPTIC.ec_add_mod(q, p, a, mod)
        self.assertEqual(pq, qp)
        if pq is not None:
            self.assertIn(pq, point_set)
        lhs = ELLIPTIC.ec_add_mod(pq, s, a, mod)
        qs = ELLIPTIC.ec_add_mod(q, s, a, mod)
        rhs = ELLIPTIC.ec_add_mod(p, qs, a, mod)
        self.assertEqual(lhs, rhs)


class TestDoublePendulumChaos(unittest.TestCase):
    def test_energy_conservation_under_rk4(self) -> None:
        state0 = np.array([1.2, -0.7, 0.2, -0.1], dtype=np.float64)
        _, states = DOUBLE_PENDULUM.integrate_rk4(state0, t_max=3.0, dt=0.005)
        self.assertTrue(np.all(np.isfinite(states)))
        energies = DOUBLE_PENDULUM.total_energy(states)
        rel_drift = float(np.max(np.abs(energies - energies[0])) / max(abs(energies[0]), 1e-12))
        self.assertLess(rel_drift, 1e-6)

    def test_cartesian_rod_lengths_are_exact(self) -> None:
        state0 = np.array([2.1, -1.3, 0.4, 0.2], dtype=np.float64)
        _, states = DOUBLE_PENDULUM.integrate_rk4(state0, t_max=1.5, dt=0.01)
        x1, y1, x2, y2 = DOUBLE_PENDULUM.cartesian_positions(states)
        len1 = np.hypot(x1, y1)
        len2 = np.hypot(x2 - x1, y2 - y1)
        np.testing.assert_allclose(len1, DOUBLE_PENDULUM.L1, atol=1e-12)
        np.testing.assert_allclose(len2, DOUBLE_PENDULUM.L2, atol=1e-12)

    def test_twin_trajectories_diverge_chaotically(self) -> None:
        s0_a = np.array([2.1, 1.9, 0.0, 0.0], dtype=np.float64)
        s0_b = s0_a + np.array([1e-6, 0.0, 0.0, 0.0], dtype=np.float64)
        _, sa = DOUBLE_PENDULUM.integrate_rk4(s0_a, t_max=6.0, dt=0.01)
        _, sb = DOUBLE_PENDULUM.integrate_rk4(s0_b, t_max=6.0, dt=0.01)
        init_sep = float(np.linalg.norm(sa[0, :2] - sb[0, :2]))
        final_sep = float(np.linalg.norm(sa[-1, :2] - sb[-1, :2]))
        self.assertGreater(final_sep, 100.0 * init_sep)


class TestLorenzAttractor(unittest.TestCase):
    def test_fixed_points_and_phase_space_divergence(self) -> None:
        # Origin is always a fixed point
        np.testing.assert_allclose(
            LORENZ.lorenz_rhs(np.array([0.0, 0.0, 0.0])),
            np.zeros(3),
            atol=1e-12,
        )
        # Convective fixed points C+/- = (+/-sqrt(beta*(rho-1)), +/-sqrt(beta*(rho-1)), rho-1)
        c_xy = math.sqrt(LORENZ.BETA * (LORENZ.RHO - 1.0))
        c_z = LORENZ.RHO - 1.0
        for sgn in (1.0, -1.0):
            rhs = LORENZ.lorenz_rhs(np.array([sgn * c_xy, sgn * c_xy, c_z]))
            np.testing.assert_allclose(rhs, np.zeros(3), atol=1e-11)

        # Constant divergence div(F) = -(sigma + 1 + beta) via central differences
        eps = 1e-6
        p = np.array([2.5, -4.1, 21.3])
        div = 0.0
        for idx in range(3):
            e = np.zeros(3)
            e[idx] = eps
            div += (LORENZ.lorenz_rhs(p + e)[idx] - LORENZ.lorenz_rhs(p - e)[idx]) / (2.0 * eps)
        self.assertAlmostEqual(div, -(LORENZ.SIGMA + 1.0 + LORENZ.BETA), places=7)

    def test_rk4_symmetry_and_boundedness(self) -> None:
        s0 = np.array([1.0, 1.0, 1.0], dtype=np.float64)
        s0_sym = np.array([-1.0, -1.0, 1.0], dtype=np.float64)
        _, tr = LORENZ.integrate_rk4(s0, t_max=4.0, dt=0.01)
        _, tr_sym = LORENZ.integrate_rk4(s0_sym, t_max=4.0, dt=0.01)
        self.assertTrue(np.all(np.isfinite(tr)))
        self.assertLess(float(np.max(np.abs(tr))), 60.0)
        # Exact (x, y, z) -> (-x, -y, z) Z2 symmetry
        np.testing.assert_allclose(tr_sym[:, :2], -tr[:, :2], atol=1e-10)
        np.testing.assert_allclose(tr_sym[:, 2], tr[:, 2], atol=1e-10)


class TestHarmonicDuffingPhase(unittest.TestCase):
    def test_resonance_branches_and_backbone_equation(self) -> None:
        omega0, zeta, beta, f0 = 1.0, 0.045, 0.35, 0.35
        res = HARMONIC.compute_resonance_branches(
            omega0=omega0, zeta=zeta, beta=beta, f0=f0
        )
        # Backbone obeys w_bb^2 = omega0^2 + 0.75 * beta * A^2
        np.testing.assert_allclose(
            res["w_bb"] ** 2,
            omega0**2 + 0.75 * beta * res["a_bb"] ** 2,
            atol=1e-12,
        )
        # Linear Lorentzian peak is near omega0 * sqrt(1 - 2*zeta^2)
        w_peak_lin = float(res["w_grid"][int(np.argmax(res["a_lin"]))])
        expected_peak = omega0 * math.sqrt(1.0 - 2.0 * zeta * zeta)
        self.assertAlmostEqual(w_peak_lin, expected_peak, delta=0.02)
        # Hardening Duffing parameters exhibit bistability folds
        self.assertGreater(len(res["w_upper"]), 10)
        self.assertGreater(len(res["w_unstable"]), 5)
        self.assertGreater(len(res["w_lower"]), 5)

    def test_chirp_rk4_returns_finite_envelopes(self) -> None:
        sim = HARMONIC.simulate_chirp_rk4(t_total=20.0, dt=0.05)
        n = len(sim["t"])
        self.assertGreater(n, 100)
        for key in ("omega", "phi", "xd", "vd", "xl", "vl", "env_duf", "env_lin"):
            self.assertEqual(sim[key].shape, (n,))
            self.assertTrue(np.all(np.isfinite(sim[key])))
        self.assertTrue(np.all(sim["env_duf"] >= 0.0))
        self.assertTrue(np.all(sim["env_lin"] >= 0.0))
        self.assertTrue(np.all(np.diff(sim["omega"]) > 0.0))


if __name__ == "__main__":
    unittest.main()
