"""Automated unit tests verifying Gullstrand paraxial optics, forward vertex-distance compensation,
Prentice's Rule prismatic alignment, astigmatic cylinder torsional tolerance, and aperture FOV."""
import math
import os
import sys
import unittest
import numpy as np

SIM_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if SIM_DIR not in sys.path:
    sys.path.insert(0, SIM_DIR)

from vertex_distance_calculator import compute_forward_compensation  # noqa: E402


def corneal_equivalent_power(f_spec: float, d_spec_mm: float = 12.0) -> float:
    """Fc = Fs / (1 - ds * Fs) where ds is in meters."""
    ds = d_spec_mm / 1000.0
    return f_spec / (1.0 - ds * f_spec)


def compensated_helmet_power(f_spec: float, d_helmet_mm: float, d_spec_mm: float = 12.0) -> float:
    """Fh = Fs / (1 + (dh - ds) * Fs) maintaining identical corneal vergence Fc."""
    delta_m = (d_helmet_mm - d_spec_mm) / 1000.0
    return f_spec / (1.0 + delta_m * f_spec)


def prentice_prism_diopters(decentration_mm: float, power_diopters: float) -> float:
    """Delta = c(cm) * |F|."""
    return (abs(decentration_mm) / 10.0) * abs(power_diopters)


def spectacle_magnification(power_diopters: float, vertex_mm: float) -> float:
    """M = 1 / (1 - d * F)."""
    return 1.0 / (1.0 - (vertex_mm / 1000.0) * power_diopters)


def astigmatic_cross_cylinder_error(cylinder_d: float, rotation_deg: float) -> float:
    """Residual obliquely crossed cylinder magnitude: F_err = 2 * |C| * sin(|delta_theta|)."""
    return 2.0 * abs(cylinder_d) * math.sin(math.radians(abs(rotation_deg)))


def binocular_horizontal_fov_deg(clear_aperture_mm: float, vertex_mm: float, half_ipd_overlap_mm: float = 28.0) -> float:
    """Effective horizontal binocular field of view at corneal vertex distance + ~8 mm nodal offset."""
    nodal_mm = vertex_mm + 8.0
    return 2.0 * math.degrees(math.atan(((clear_aperture_mm / 2.0) + half_ipd_overlap_mm) / nodal_mm))


class TestHelmetOpticsPhysics(unittest.TestCase):
    def test_corneal_vergence_roundtrip(self):
        """Compensated helmet lens at 30 mm must deliver the exact same corneal power Fc as 12 mm spectacles."""
        for f_s in (-8.0, -5.0, -2.0, +2.5, +4.0):
            fc_from_spec = corneal_equivalent_power(f_s, 12.0)
            fh_at_30 = compensated_helmet_power(f_s, 30.0, 12.0)
            fc_from_helmet = corneal_equivalent_power(fh_at_30, 30.0)
            self.assertAlmostEqual(fc_from_spec, fc_from_helmet, places=6)

    def test_myopic_forward_shift_increases_negative_magnitude(self):
        """Moving a myopic (-5.00 D) lens forward from 12 mm to 30 mm requires stronger minus power (-5.49 D)."""
        fh = compensated_helmet_power(-5.0, 30.0, 12.0)
        self.assertAlmostEqual(fh, -5.4945, places=3)
        self.assertLess(fh, -5.0)

    def test_hyperopic_forward_shift_reduces_plus_power(self):
        """Moving a hyperopic (+4.00 D) lens forward from 12 mm to 30 mm requires less plus power (+3.73 D)."""
        fh = compensated_helmet_power(+4.0, 30.0, 12.0)
        self.assertAlmostEqual(fh, +3.7313, places=3)
        self.assertLess(fh, +4.0)

    def test_cli_calculator_module_agreement(self):
        """CLI helper compute_forward_compensation agrees with analytical equations and 0.25 D clinical rounding."""
        row = compute_forward_compensation(-4.50, insert_vd_mm=30.0, spectacle_vd_mm=12.0)
        self.assertAlmostEqual(row["corneal_fc_d"], -4.26945, places=4)
        self.assertAlmostEqual(row["helmet_fh_d"], -4.8966, places=3)
        self.assertAlmostEqual(row["clinical_quarter_d"], -5.00, places=2)

    def test_prentice_rule_benchmark(self):
        """Documented archive benchmark: 2 mm decentration on -4.00 D produces 0.8 prism diopters."""
        delta = prentice_prism_diopters(2.0, -4.0)
        self.assertAlmostEqual(delta, 0.8, places=6)

    def test_prentice_detent_budget_under_iso_comfort(self):
        """0.65 mm rail detent accuracy keeps induced prism <= 0.33 Delta for up to 5.00 D sphere power."""
        self.assertLessEqual(prentice_prism_diopters(0.65, -5.0), 0.33)

    def test_magnification_minification_shift(self):
        """Documented archive benchmark: -4.00 D shifts from ~0.94x at 15 mm to ~0.89x at 30 mm."""
        m15 = spectacle_magnification(-4.0, 15.0)
        m30 = spectacle_magnification(-4.0, 30.0)
        self.assertAlmostEqual(m15, 1.0 / 1.06, places=4)
        self.assertLess(m30, m15)

    def test_astigmatic_torsional_two_degree_budget(self):
        """At +/-2.0 deg twist, a -2.50 D toric cylinder induces < 0.18 D residual cross-cylinder error."""
        err_2deg = astigmatic_cross_cylinder_error(-2.50, 2.0)
        err_5deg = astigmatic_cross_cylinder_error(-2.50, 5.0)
        self.assertLess(err_2deg, 0.18)
        self.assertGreater(err_5deg, 0.40)

    def test_binocular_fov_at_53mm_aperture(self):
        """53 mm clear aperture at 30 mm VD subtends ~110.2 deg binocular horizontal FOV."""
        fov = binocular_horizontal_fov_deg(53.0, 30.0, 28.0)
        self.assertGreater(fov, 108.0)
        self.assertLess(fov, 113.0)

    def test_paraxial_translation_determinant(self):
        """Paraxial translation matrix in homogeneous medium preserves unit determinant."""
        d_mm, n = 30.0, 1.0
        mat = np.array([[1.0, d_mm / n], [0.0, 1.0]])
        self.assertAlmostEqual(float(np.linalg.det(mat)), 1.0, places=9)


if __name__ == "__main__":
    unittest.main()
