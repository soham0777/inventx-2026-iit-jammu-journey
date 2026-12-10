"""Automated unit tests verifying Gullstrand paraxial optics, vertex distance compensation,
Prentice's Rule prismatic alignment, and magnification formulas."""
import math
import unittest
import numpy as np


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

    def test_prentice_rule_benchmark(self):
        """Documented archive benchmark: 2 mm decentration on -4.00 D produces 0.8 prism diopters."""
        delta = prentice_prism_diopters(2.0, -4.0)
        self.assertAlmostEqual(delta, 0.8, places=6)

    def test_magnification_minification_shift(self):
        """Documented archive benchmark: -4.00 D shifts from ~0.94x at 15 mm to ~0.89x at 30 mm."""
        m15 = spectacle_magnification(-4.0, 15.0)
        m30 = spectacle_magnification(-4.0, 30.0)
        self.assertAlmostEqual(m15, 1.0 / 1.06, places=4)
        self.assertLess(m30, m15)

    def test_paraxial_translation_determinant(self):
        """Paraxial translation matrix in homogeneous medium preserves unit determinant."""
        d_mm, n = 30.0, 1.0
        mat = np.array([[1.0, d_mm / n], [0.0, 1.0]])
        self.assertAlmostEqual(float(np.linalg.det(mat)), 1.0, places=9)


if __name__ == "__main__":
    unittest.main()
