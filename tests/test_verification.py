"""Additive deterministic physics, boundary-condition, and metadata sanity tests."""

from __future__ import annotations

import importlib.util
import math
import struct
import unittest
from pathlib import Path
from types import ModuleType

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
EXAMPLES_DIR = REPO_ROOT / "examples"


def _load_example(filename: str) -> ModuleType:
    path = EXAMPLES_DIR / filename
    spec = importlib.util.spec_from_file_location(f"stem_ver_{path.stem}", path)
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


class TestHofstadterConservationAndBounds(unittest.TestCase):
    def test_brillouin_periodicity_zero_trace_and_flux_symmetry(self) -> None:
        for p, q in ((1, 2), (1, 3), (2, 5), (3, 7)):
            e_base = HOFSTADTER.harper_eigenvalues(p, q, 0.31, -0.47)
            e_repeat = HOFSTADTER.harper_eigenvalues(p, q, 0.31, -0.47)
            np.testing.assert_array_equal(e_base, e_repeat)

            # Traceless Harper Hamiltonian for coprime p/q with q >= 2
            self.assertAlmostEqual(float(np.sum(e_base)), 0.0, places=11)
            self.assertTrue(np.all(np.isfinite(e_base)))
            self.assertTrue(np.all(np.abs(e_base) <= 4.0 + 1e-12))

            # Magnetic Brillouin-zone periodicity: kx -> kx + 2*pi/q, ky -> ky + 2*pi
            e_shift_x = HOFSTADTER.harper_eigenvalues(p, q, 0.31 + 2.0 * math.pi / q, -0.47)
            e_shift_y = HOFSTADTER.harper_eigenvalues(p, q, 0.31, -0.47 + 2.0 * math.pi)
            np.testing.assert_allclose(e_shift_x, e_base, atol=1e-12)
            np.testing.assert_allclose(e_shift_y, e_base, atol=1e-12)

            # Reflection symmetry alpha <-> 1 - alpha with ky -> -ky
            e_reflected = HOFSTADTER.harper_eigenvalues(q - p, q, 0.31, 0.47)
            np.testing.assert_allclose(e_reflected, e_base, atol=1e-12)

    def test_butterfly_segments_counts_bounds_and_determinism(self) -> None:
        segs_a, energies_a, n_flux_a = HOFSTADTER.compute_butterfly_segments(q_max=8)
        segs_b, energies_b, n_flux_b = HOFSTADTER.compute_butterfly_segments(q_max=8)

        # Endpoints {0, 1} plus sum_{q=2}^{8} phi(q) = 2 + (1+2+2+4+2+6+4) = 23
        self.assertEqual(n_flux_a, 23)
        self.assertEqual(n_flux_a, n_flux_b)
        np.testing.assert_array_equal(segs_a, segs_b)
        np.testing.assert_array_equal(energies_a, energies_b)

        self.assertEqual(segs_a.ndim, 3)
        self.assertEqual(segs_a.shape[1:], (2, 2))
        self.assertTrue(np.all(np.isfinite(segs_a)))
        self.assertTrue(np.all(np.isfinite(energies_a)))
        self.assertTrue(np.all((segs_a[:, :, 0] >= 0.0) & (segs_a[:, :, 0] <= 1.0)))
        self.assertTrue(np.all(np.abs(segs_a[:, :, 1]) <= 4.05))
        self.assertTrue(np.all(energies_a >= 0.0))

    def test_q3_bloch_bands_periodic_and_traceless(self) -> None:
        kx, bands = HOFSTADTER.compute_q3_bloch_bands(n_k=25)
        self.assertAlmostEqual(float(kx[0]), -math.pi, places=12)
        self.assertAlmostEqual(float(kx[-1]), math.pi, places=12)
        np.testing.assert_allclose(bands[0], bands[-1], atol=1e-12)
        np.testing.assert_allclose(np.sum(bands, axis=1), 0.0, atol=1e-11)


class TestEllipticCurveInvariants(unittest.TestCase):
    def test_real_curve_commutativity_associativity_and_tangent_limit(self) -> None:
        a, b = -3.0, 3.0
        p = (-1.65, math.sqrt((-1.65) ** 3 + a * (-1.65) + b))
        q = (0.35, math.sqrt(0.35**3 + a * 0.35 + b))
        s = (-1.0, math.sqrt((-1.0) ** 3 + a * (-1.0) + b))

        # Commutativity
        pq, _, _ = ELLIPTIC.ec_add_real(p, q, a)
        qp, _, _ = ELLIPTIC.ec_add_real(q, p, a)
        np.testing.assert_allclose(pq, qp, atol=1e-12)

        # Associativity (P + Q) + S == P + (Q + S)
        lhs, _, _ = ELLIPTIC.ec_add_real(pq, s, a)
        qs, _, _ = ELLIPTIC.ec_add_real(q, s, a)
        rhs, _, _ = ELLIPTIC.ec_add_real(p, qs, a)
        np.testing.assert_allclose(lhs, rhs, atol=1e-10)

        # Secant slope converges to tangent slope as Q -> P
        eps = 1e-6
        px_eps = p[0] + eps
        p_near = (px_eps, math.sqrt(px_eps**3 + a * px_eps + b))
        _, _, lam_sec = ELLIPTIC.ec_add_real(p, p_near, a)
        _, _, lam_tan = ELLIPTIC.ec_add_real(p, p, a)
        self.assertAlmostEqual(lam_sec, lam_tan, places=5)

    def test_f67_hasse_bound_identity_and_order_divides_group_size(self) -> None:
        a, b, mod = 2, 3, 67
        xs_a, ys_a = ELLIPTIC.ec_points_mod(a, b, mod)
        xs_b, ys_b = ELLIPTIC.ec_points_mod(a, b, mod)
        np.testing.assert_array_equal(xs_a, xs_b)
        np.testing.assert_array_equal(ys_a, ys_b)

        # Hasse bound: |#E(F_p) - (p + 1)| <= 2 * sqrt(p)
        group_order = len(xs_a) + 1
        self.assertLessEqual(abs(group_order - (mod + 1)), 2.0 * math.sqrt(mod))
        self.assertIsNone(ELLIPTIC.ec_add_mod(None, None, a, mod))

        # Order of any affine point divides #E(F_p)
        gen = (int(xs_a[0]), int(ys_a[0]))
        cur: tuple[int, int] | None = gen
        pt_order = 1
        while cur is not None and pt_order <= group_order + 1:
            cur = ELLIPTIC.ec_add_mod(cur, gen, a, mod)
            pt_order += 1
        self.assertIsNone(cur)
        self.assertEqual(group_order % pt_order, 0)


class TestDoublePendulumBoundaryAndConvergence(unittest.TestCase):
    def test_equilibria_parity_and_energy_rate_zero(self) -> None:
        for eq in (
            np.array([0.0, 0.0, 0.0, 0.0]),
            np.array([math.pi, math.pi, 0.0, 0.0]),
            np.array([0.0, math.pi, 0.0, 0.0]),
        ):
            np.testing.assert_allclose(DOUBLE_PENDULUM.derivatives(eq), np.zeros(4), atol=1e-12)

        # Odd parity: f(-y) = -f(y)
        state = np.array([1.1, -0.6, 0.45, -0.8], dtype=np.float64)
        np.testing.assert_allclose(
            DOUBLE_PENDULUM.derivatives(-state),
            -DOUBLE_PENDULUM.derivatives(state),
            atol=1e-12,
        )

        # Directional derivative of Hamiltonian energy along vector field vanishes
        eps = 1e-6
        rhs = DOUBLE_PENDULUM.derivatives(state)
        grad_e = np.empty(4, dtype=np.float64)
        for i in range(4):
            e_vec = np.zeros(4, dtype=np.float64)
            e_vec[i] = eps
            ep = DOUBLE_PENDULUM.total_energy((state + e_vec)[None, :])[0]
            em = DOUBLE_PENDULUM.total_energy((state - e_vec)[None, :])[0]
            grad_e[i] = (ep - em) / (2.0 * eps)
        self.assertAlmostEqual(float(np.dot(grad_e, rhs)), 0.0, places=7)

    def test_zero_duration_time_reversal_rk4_order_and_cartesian_bounds(self) -> None:
        s0 = np.array([0.9, -0.5, 0.3, -0.2], dtype=np.float64)
        t0, y0 = DOUBLE_PENDULUM.integrate_rk4(s0, t_max=0.0, dt=0.01)
        np.testing.assert_array_equal(t0, np.array([0.0]))
        np.testing.assert_array_equal(y0, s0[None, :])

        # Determinism
        t_a, tr_a = DOUBLE_PENDULUM.integrate_rk4(s0, t_max=2.0, dt=0.01)
        t_b, tr_b = DOUBLE_PENDULUM.integrate_rk4(s0, t_max=2.0, dt=0.01)
        np.testing.assert_array_equal(t_a, t_b)
        np.testing.assert_array_equal(tr_a, tr_b)

        # Time-reversal symmetry with velocity sign flip
        s_mid = tr_a[-1].copy()
        s_mid[2:] *= -1.0
        _, tr_rev = DOUBLE_PENDULUM.integrate_rk4(s_mid, t_max=2.0, dt=0.01)
        s_back = tr_rev[-1].copy()
        s_back[2:] *= -1.0
        np.testing.assert_allclose(s_back, s0, atol=1e-5)

        # RK4 energy drift drops steeply when dt is halved
        _, tr_coarse = DOUBLE_PENDULUM.integrate_rk4(s0, t_max=2.0, dt=0.02)
        e_coarse = DOUBLE_PENDULUM.total_energy(tr_coarse)
        e_fine = DOUBLE_PENDULUM.total_energy(tr_a)
        drift_coarse = float(np.max(np.abs(e_coarse - e_coarse[0])))
        drift_fine = float(np.max(np.abs(e_fine - e_fine[0])))
        self.assertLess(drift_fine, drift_coarse / 8.0)

        # Exact Cartesian boundary conditions and reach bound
        bnd = np.array([[0.0, 0.0, 0.0, 0.0], [math.pi / 2.0, math.pi / 2.0, 0.0, 0.0]])
        x1, y1, x2, y2 = DOUBLE_PENDULUM.cartesian_positions(bnd)
        np.testing.assert_allclose(
            [x1[0], y1[0], x2[0], y2[0]],
            [0.0, -DOUBLE_PENDULUM.L1, 0.0, -(DOUBLE_PENDULUM.L1 + DOUBLE_PENDULUM.L2)],
            atol=1e-12,
        )
        np.testing.assert_allclose(
            [x1[1], y1[1], x2[1], y2[1]],
            [DOUBLE_PENDULUM.L1, 0.0, DOUBLE_PENDULUM.L1 + DOUBLE_PENDULUM.L2, 0.0],
            atol=1e-12,
        )
        _, _, rx, ry = DOUBLE_PENDULUM.cartesian_positions(tr_a)
        self.assertTrue(np.all(np.hypot(rx, ry) <= DOUBLE_PENDULUM.L1 + DOUBLE_PENDULUM.L2 + 1e-12))


class TestLorenzBoundaryAndDeterminism(unittest.TestCase):
    def test_z_axis_exact_decay_and_equilibrium_invariance(self) -> None:
        # On z-axis (x=y=0), z(t) = z0 * exp(-beta * t) exactly
        z0 = 15.0
        t, tr = LORENZ.integrate_rk4(np.array([0.0, 0.0, z0]), t_max=1.5, dt=0.01)
        expected_z = z0 * np.exp(-LORENZ.BETA * t)
        np.testing.assert_allclose(tr[:, 0], 0.0, atol=1e-15)
        np.testing.assert_allclose(tr[:, 1], 0.0, atol=1e-15)
        np.testing.assert_allclose(tr[:, 2], expected_z, rtol=1e-7)

        # Equilibrium C+ remains stationary under RK4
        c_xy = math.sqrt(LORENZ.BETA * (LORENZ.RHO - 1.0))
        c_plus = np.array([c_xy, c_xy, LORENZ.RHO - 1.0], dtype=np.float64)
        _, tr_eq = LORENZ.integrate_rk4(c_plus, t_max=1.0, dt=0.01)
        np.testing.assert_allclose(tr_eq, np.broadcast_to(c_plus, tr_eq.shape), atol=1e-10)

        # Zero-duration boundary and exact determinism
        t0, y0 = LORENZ.integrate_rk4(c_plus, t_max=0.0, dt=0.01)
        np.testing.assert_array_equal(t0, np.array([0.0]))
        np.testing.assert_array_equal(y0, c_plus[None, :])
        _, tr_a = LORENZ.integrate_rk4(np.array([1.0, 2.0, 3.0]), t_max=2.0, dt=0.01)
        _, tr_b = LORENZ.integrate_rk4(np.array([1.0, 2.0, 3.0]), t_max=2.0, dt=0.01)
        np.testing.assert_array_equal(tr_a, tr_b)


class TestHarmonicDuffingBoundaryAndDeterminism(unittest.TestCase):
    def test_linear_limit_and_chirp_phase_identity(self) -> None:
        sim_lin = HARMONIC.simulate_chirp_rk4(beta=0.0, t_total=15.0, dt=0.05)
        sim_nl = HARMONIC.simulate_chirp_rk4(beta=0.35, t_total=15.0, dt=0.05)
        sim_nl_2 = HARMONIC.simulate_chirp_rk4(beta=0.35, t_total=15.0, dt=0.05)

        # In linear limit beta=0, Duffing trajectory equals linear reference identically
        np.testing.assert_allclose(sim_lin["xd"], sim_lin["xl"], atol=1e-13)
        np.testing.assert_allclose(sim_lin["vd"], sim_lin["vl"], atol=1e-13)

        # Linear reference is invariant to nonlinear beta parameter
        np.testing.assert_array_equal(sim_lin["xl"], sim_nl["xl"])
        np.testing.assert_array_equal(sim_lin["vl"], sim_nl["vl"])

        # Exact determinism
        for key in sim_nl:
            np.testing.assert_array_equal(sim_nl[key], sim_nl_2[key])

        # Instantaneous phase equals integral of instantaneous frequency
        t = sim_nl["t"]
        w = sim_nl["omega"]
        expected_phi = w[0] * t + 0.5 * ((w[-1] - w[0]) / t[-1]) * (t**2)
        np.testing.assert_allclose(sim_nl["phi"], expected_phi, atol=1e-12)

    def test_resonance_branches_linear_limit_is_finite_and_non_negative(self) -> None:
        res = HARMONIC.compute_resonance_branches(omega0=1.0, zeta=0.2, beta=0.0, f0=0.4)
        for key, arr in res.items():
            self.assertTrue(np.all(np.isfinite(arr)), f"Non-finite values in {key}")
            if key.startswith("a_"):
                self.assertTrue(np.all(arr >= 0.0), f"Negative amplitude in {key}")
            else:
                self.assertTrue(np.all(arr > 0.0), f"Non-positive frequency in {key}")


class TestPreviewMediaMetadata(unittest.TestCase):
    def test_visual_assets_have_valid_headers_and_16_9_aspect_ratio(self) -> None:
        media_files = sorted(
            list((REPO_ROOT / "previews").iterdir()) + list((REPO_ROOT / "assets").iterdir())
        )
        self.assertGreaterEqual(len(media_files), 6)
        for path in media_files:
            data = path.read_bytes()
            self.assertGreater(len(data), 1024, f"Unexpectedly tiny media file: {path}")
            if path.suffix.lower() == ".png":
                self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n", f"Invalid PNG header: {path}")
                width, height = struct.unpack(">II", data[16:24])
            elif path.suffix.lower() == ".gif":
                self.assertIn(data[:6], (b"GIF87a", b"GIF89a"), f"Invalid GIF header: {path}")
                width, height = struct.unpack("<HH", data[6:10])
            else:
                continue
            self.assertGreater(width, 0)
            self.assertGreater(height, 0)
            self.assertAlmostEqual(width / height, 16.0 / 9.0, places=4, msg=f"Bad aspect: {path}")
            if "_1920x1080" in path.stem:
                self.assertEqual((width, height), (1920, 1080), f"Mismatch in {path.name}")


if __name__ == "__main__":
    unittest.main()
