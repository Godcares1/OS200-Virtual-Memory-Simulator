
"""
Project: Virtual Memory Management Simulator
Course: OS200 - Operating Systems
Module 1: Paging and TLB Address Translation

Owner: Group Member 1

Implements:
- Virtual address translation
- Page table lookup
- TLB hit and miss tracking
- Page fault detection
- Physical address calculation
"""

from collections import OrderedDict
import math


class PagingTLBSimulator:

    def __init__(
        self,
        page_size=1024,
        frame_count=4,
        tlb_size=4
    ):
        if page_size <= 0:
            raise ValueError("Page size must be positive.")

        if frame_count <= 0:
            raise ValueError("Frame count must be positive.")

        if tlb_size < 0:
            raise ValueError("TLB size cannot be negative.")

        self.page_size = page_size
        self.frame_count = frame_count
        self.tlb_size = tlb_size

        self.page_table = {}
        self.tlb = OrderedDict()

        self.tlb_hits = 0
        self.tlb_misses = 0
        self.page_faults = 0

    def load_page(self, page_number, frame_number):
        """Load a virtual page into a physical frame."""

        if page_number < 0:
            raise ValueError("Page number cannot be negative.")

        if not 0 <= frame_number < self.frame_count:
            raise ValueError("Invalid physical frame number.")

        # Remove an old mapping if the frame is being reused.
        for old_page, old_frame in list(self.page_table.items()):
            if old_frame == frame_number and old_page != page_number:
                del self.page_table[old_page]
                self.tlb.pop(old_page, None)

        self.page_table[page_number] = frame_number
        self.tlb.pop(page_number, None)

    def _enforce_tlb_limit(self):
        """Remove the oldest entry when the TLB is full."""

        while len(self.tlb) > self.tlb_size:
            self.tlb.popitem(last=False)

    def translate_address(self, virtual_address):
        """
        Translate a virtual address into a physical address.

        Returns a dictionary containing translation details.
        """
        if isinstance(virtual_address, bool) or not isinstance(virtual_address, int) or virtual_address < 0:
            raise ValueError("Virtual address must be a non-negative integer.")
        
        page_number = virtual_address // self.page_size
        offset = virtual_address % self.page_size

        result = {
            "virtual_address": virtual_address,
            "page_number": page_number,
            "offset": offset,
            "tlb_status": None,
            "page_fault": False,
            "frame_number": None,
            "physical_address": None,
        }

        # Check the TLB first.
        if page_number in self.tlb:
            self.tlb_hits += 1
            result["tlb_status"] = "HIT"

            frame_number = self.tlb.pop(page_number)
            self.tlb[page_number] = frame_number

        else:
            self.tlb_misses += 1
            result["tlb_status"] = "MISS"

            # Check the page table.
            if page_number not in self.page_table:
                self.page_faults += 1
                result["page_fault"] = True
                result["tlb_status"] = "PAGE FAULT"
                return result

            frame_number = self.page_table[page_number]

            # Add the translation to the TLB.
            if self.tlb_size > 0:
                self.tlb[page_number] = frame_number
                self._enforce_tlb_limit()

        physical_address = (
            frame_number * self.page_size + offset
        )

        result["frame_number"] = frame_number
        result["physical_address"] = physical_address

        return result

    def get_statistics(self):
        """Return TLB and page fault statistics."""

        total = self.tlb_hits + self.tlb_misses

        hit_rate = (
            self.tlb_hits / total * 100
            if total else 0
        )

        return {
            "tlb_hits": self.tlb_hits,
            "tlb_misses": self.tlb_misses,
            "page_faults": self.page_faults,
            "tlb_hit_rate": round(hit_rate, 2),
            "total_translations": total
        }

    def reset(self):
        """Reset translation statistics and TLB contents."""

        self.tlb.clear()
        self.tlb_hits = 0
        self.tlb_misses = 0
        self.page_faults = 0
