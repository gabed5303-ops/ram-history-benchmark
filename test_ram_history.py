import unittest

import ram_history


class RamHistoryTests(unittest.TestCase):
    def test_milestones_are_chronological(self) -> None:
        years = [m.year for m in ram_history.MILESTONES]
        self.assertEqual(years, sorted(years))

    def test_ddr_bandwidth_formula(self) -> None:
        self.assertAlmostEqual(ram_history.calculate_ddr_bandwidth_mb_s(100), 800.0)
        self.assertAlmostEqual(ram_history.calculate_ddr_bandwidth_mb_s(400), 3200.0)
        self.assertAlmostEqual(ram_history.calculate_ddr_bandwidth_mb_s(3200), 25600.0)
        self.assertAlmostEqual(ram_history.calculate_ddr_bandwidth_mb_s(4800), 38400.0)
        self.assertAlmostEqual(ram_history.calculate_ddr_bandwidth_mb_s(4800, channels=2), 76800.0)

    def test_milestone_bandwidth_matches_jedec_spec(self) -> None:
        expected = {
            "pc100": 800.0,
            "ddr-400": 3200.0,
            "ddr2-800": 6400.0,
            "ddr3-1600": 12800.0,
            "ddr4-3200": 25600.0,
            "ddr5-4800": 38400.0,
        }
        for key, bw in expected.items():
            milestone = ram_history.find_milestone(key)
            self.assertIsNotNone(milestone)
            assert milestone is not None
            self.assertAlmostEqual(milestone.bandwidth_mb_s, bw)

    def test_find_milestone_missing(self) -> None:
        self.assertIsNone(ram_history.find_milestone("ddr99"))

    def test_invalid_bandwidth_inputs(self) -> None:
        with self.assertRaises(ValueError):
            ram_history.calculate_ddr_bandwidth_mb_s(0)
        with self.assertRaises(ValueError):
            ram_history.calculate_ddr_bandwidth_mb_s(3200, channels=0)


if __name__ == "__main__":
    unittest.main()
