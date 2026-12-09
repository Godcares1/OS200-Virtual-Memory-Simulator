
import unittest

from modules.page_replacement import PageReplacementSimulator


class TestPageReplacementSimulator(unittest.TestCase):

    def setUp(self):
        self.reference_string = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        self.simulator = PageReplacementSimulator(
            self.reference_string, 3
        )

    def test_fifo_page_faults(self):
        result = self.simulator.simulate("FIFO")
        self.assertEqual(result["page_faults"], 9)

    def test_lru_page_faults(self):
        result = self.simulator.simulate("LRU")
        self.assertEqual(result["page_faults"], 10)

    def test_optimal_page_faults(self):
        result = self.simulator.simulate("OPTIMAL")
        self.assertEqual(result["page_faults"], 7)

    def test_clock_page_faults(self):
        result = self.simulator.simulate("CLOCK")
        self.assertEqual(result["page_faults"], 9)

    def test_comparison_contains_all_algorithms(self):
        results = self.simulator.compare_algorithms()

        self.assertEqual(
            set(results.keys()),
            {"FIFO", "LRU", "OPTIMAL", "CLOCK"}
        )

    def test_invalid_algorithm(self):
        with self.assertRaises(ValueError):
            self.simulator.simulate("RANDOM")

    def test_invalid_frame_count(self):
        with self.assertRaises(ValueError):
            PageReplacementSimulator([1, 2, 3], 0)


if __name__ == "__main__":
    unittest.main()
