
import unittest

from modules.paging_tlb import PagingTLBSimulator


class TestPagingTLBSimulator(unittest.TestCase):

    def setUp(self):
        self.simulator = PagingTLBSimulator(
            page_size=1024,
            frame_count=4,
            tlb_size=4
        )

    def test_physical_address_translation(self):
        self.simulator.load_page(0, 2)

        result = self.simulator.translate_address(100)

        self.assertEqual(result["physical_address"], 2148)
        self.assertEqual(result["frame_number"], 2)

    def test_first_access_miss_second_access_hit(self):
        self.simulator.load_page(0, 2)

        first = self.simulator.translate_address(100)
        second = self.simulator.translate_address(150)

        self.assertEqual(first["tlb_status"], "MISS")
        self.assertEqual(second["tlb_status"], "HIT")

    def test_page_fault_for_unloaded_page(self):
        result = self.simulator.translate_address(2500)

        self.assertTrue(result["page_fault"])
        self.assertEqual(result["tlb_status"], "PAGE FAULT")

    def test_invalid_virtual_address(self):
        with self.assertRaises(ValueError):
            self.simulator.translate_address(-1)

    def test_invalid_frame_number(self):
        with self.assertRaises(ValueError):
            self.simulator.load_page(0, 5)


if __name__ == "__main__":
    unittest.main()
