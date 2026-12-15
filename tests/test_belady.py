
import unittest

from modules.belady_anomaly import BeladyAnomalySimulator

class TestBeladyAnomalySimulator(unittest.TestCase):

    def setUp(self):
        self.reference_string = [
            1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5
        ]

        self.simulator = BeladyAnomalySimulator(
            self.reference_string
        )

    def test_three_frame_page_faults(self):
        result = self.simulator.simulate_fifo(3)
        self.assertEqual(result["page_faults"], 9)

    def test_four_frame_page_faults(self):
        result = self.simulator.simulate_fifo(4)
        self.assertEqual(result["page_faults"], 10)

    def test_anomaly_detection(self):
        result = self.simulator.analyze(3, 4)
        self.assertTrue(result["anomaly_detected"])

    def test_frame_analysis_range(self):
        result = self.simulator.analyze(3, 5)

        self.assertEqual(
            [item["frames"] for item in result["results"]],
            [3, 4, 5]
        )

    def test_invalid_frame_count(self):
        with self.assertRaises(ValueError):
            self.simulator.simulate_fifo(0)

    def test_invalid_reference_string(self):
        with self.assertRaises(ValueError):
            BeladyAnomalySimulator([1, -2, 3])

    def test_boolean_page_reference(self):
        with self.assertRaises(ValueError):
            BeladyAnomalySimulator([1, True, 3])

    def test_boolean_frame_count(self):
        with self.assertRaises(ValueError):
            self.simulator.simulate_fifo(True)

    def test_empty_reference_string(self):
        with self.assertRaises(ValueError):
            BeladyAnomalySimulator([])

    def test_boolean_frame_range(self):
        with self.assertRaises(ValueError):
            self.simulator.analyze(True, 4)

    def test_invalid_frame_range(self):
        with self.assertRaises(ValueError):
            self.simulator.analyze(-1, 4)

if __name__ == "__main__":
    unittest.main()