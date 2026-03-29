import unittest

from lcm_hcf_calculator import compute_hcf, compute_lcm


class TestLcmHcfCalculator(unittest.TestCase):
    def test_12_and_18(self) -> None:
        hcf = compute_hcf(12, 18)
        lcm = compute_lcm(12, 18, hcf)
        self.assertEqual(hcf, 6)
        self.assertEqual(lcm, 36)

    def test_7_and_5(self) -> None:
        hcf = compute_hcf(7, 5)
        lcm = compute_lcm(7, 5, hcf)
        self.assertEqual(hcf, 1)
        self.assertEqual(lcm, 35)

    def test_0_and_10(self) -> None:
        hcf = compute_hcf(0, 10)
        lcm = compute_lcm(0, 10, hcf)
        self.assertEqual(hcf, 10)
        self.assertEqual(lcm, 0)

    def test_0_and_0(self) -> None:
        hcf = compute_hcf(0, 0)
        lcm = compute_lcm(0, 0, hcf)
        self.assertEqual(hcf, 0)
        self.assertEqual(lcm, 0)

    def test_negative_and_positive(self) -> None:
        hcf = compute_hcf(-8, 12)
        lcm = compute_lcm(-8, 12, hcf)
        self.assertEqual(hcf, 4)
        self.assertEqual(lcm, 24)


if __name__ == "__main__":
    unittest.main()
