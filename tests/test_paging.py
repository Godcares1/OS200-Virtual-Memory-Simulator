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

    def test_zero_sized_tlb(self):
        simulator = PagingTLBSimulator(
            page_size=1024,
            frame_count=4,
            tlb_size=0
        )
        simulator.load_page(0, 2)

        first = simulator.translate_address(100)
        second = simulator.translate_address(150)

        self.assertEqual(first["tlb_status"], "MISS")
        self.assertEqual(second["tlb_status"], "MISS")
        self.assertEqual(simulator.get_statistics()["tlb_hits"], 0)

    def test_tlb_eviction(self):
        simulator = PagingTLBSimulator(
            page_size=1024,
            frame_count=4,
            tlb_size=2
        )

        simulator.load_page(0, 0)
        simulator.load_page(1, 1)
        simulator.load_page(2, 2)

        simulator.translate_address(0)
        simulator.translate_address(1024)
        simulator.translate_address(2048)

        self.assertNotIn(0, simulator.tlb)
        self.assertIn(1, simulator.tlb)
        self.assertIn(2, simulator.tlb)

    def test_frame_reuse_removes_old_mapping(self):
        self.simulator.load_page(0, 1)
        self.simulator.translate_address(100)

        self.simulator.load_page(1, 1)

        self.assertNotIn(0, self.simulator.page_table)
        self.assertIn(1, self.simulator.page_table)
        self.assertNotIn(0, self.simulator.tlb)

    def test_reset_statistics_and_tlb(self):
        self.simulator.load_page(0, 2)
        self.simulator.translate_address(100)
        self.simulator.translate_address(150)

        self.simulator.reset()

        stats = self.simulator.get_statistics()

        self.assertEqual(stats["tlb_hits"], 0)
        self.assertEqual(stats["tlb_misses"], 0)
        self.assertEqual(stats["page_faults"], 0)
        self.assertEqual(stats["total_translations"], 0)
        self.assertEqual(len(self.simulator.tlb), 0)

    def test_boolean_virtual_address(self):
        with self.assertRaises(ValueError):
            self.simulator.translate_address(True)


if __name__ == "__main__":
    unittest.main()
