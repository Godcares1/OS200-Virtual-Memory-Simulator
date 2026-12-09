
"""
Project: Virtual Memory Management Simulator
Course: Operating Systems - OS200
Module: Shared Core Configuration

Purpose:
Central configuration for memory simulation.
"""

APP_NAME = "Virtual Memory Management Simulator"
APP_VERSION = "1.0.0"

# Default memory configuration
DEFAULT_PAGE_SIZE = 1024
DEFAULT_FRAME_COUNT = 3
DEFAULT_PHYSICAL_MEMORY_SIZE = 4096
DEFAULT_VIRTUAL_MEMORY_SIZE = 16384

# TLB configuration
DEFAULT_TLB_SIZE = 4

# Interface configuration
WINDOW_WIDTH = 1366
WINDOW_HEIGHT = 768

APP_BACKGROUND = "#07111F"
PANEL_BACKGROUND = "#101F32"
CARD_BACKGROUND = "#142940"

PRIMARY_COLOR = "#00D9E8"
SECONDARY_COLOR = "#00A6B8"
SUCCESS_COLOR = "#20D6A0"
WARNING_COLOR = "#FFB547"
ERROR_COLOR = "#FF5C75"

TEXT_COLOR = "#EAF4FF"
MUTED_TEXT_COLOR = "#8FA8C3"

# Available page replacement algorithms
REPLACEMENT_ALGORITHMS = [
    "FIFO",
    "LRU",
    "Optimal",
    "Clock"
]


def validate_memory_settings(
    page_size,
    frame_count,
    tlb_size
):
    """Validate memory configuration parameters."""

    if not isinstance(page_size, int) or page_size <= 0:
        raise ValueError("Page size must be a positive integer.")

    if not isinstance(frame_count, int) or frame_count <= 0:
        raise ValueError("Frame count must be a positive integer.")

    if not isinstance(tlb_size, int) or tlb_size < 0:
        raise ValueError("TLB size cannot be negative.")

    return True
