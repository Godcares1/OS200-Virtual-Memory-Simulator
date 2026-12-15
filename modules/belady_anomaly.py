
"""
Project: Virtual Memory Management Simulator
Course: OS200 - Operating Systems
Module 3: Belady's Anomaly Demonstration

Demonstrates how increasing the number of frames can
sometimes increase page faults under FIFO replacement.
"""

class BeladyAnomalySimulator:

    def __init__(self, reference_string):
        if not isinstance(reference_string, (list, tuple)) or not reference_string:
            raise ValueError("Reference string must be a non-empty list or tuple.")

        if any(isinstance(page, bool) or not isinstance(page, int) or page < 0
               for page in reference_string):
            raise ValueError("Page references must be non-negative integers.")

        self.reference_string = list(reference_string)

    def simulate_fifo(self, frame_count):

        if isinstance(frame_count, bool) or not isinstance(frame_count, int) or frame_count <= 0:
            raise ValueError("Frame count must be a positive integer.")

        frames = []
        pointer = 0
        page_faults = 0
        history = []

        for step, page in enumerate(self.reference_string, start=1):

            hit = page in frames

            if hit:
                status = "HIT"

            else:
                status = "FAULT"
                page_faults += 1

                if len(frames) < frame_count:
                    frames.append(page)

                else:
                    frames[pointer] = page
                    pointer = (pointer + 1) % frame_count

            history.append({
                "step": step,
                "page": page,
                "frames": frames.copy(),
                "status": status,
                "page_faults": page_faults
            })

        return {
            "algorithm": "FIFO",
            "frame_count": frame_count,
            "reference_string": self.reference_string,
            "page_faults": page_faults,
            "history": history
        }

    def analyze(self, min_frames=1, max_frames=7):

        if (isinstance(min_frames, bool) or isinstance(max_frames, bool)
                or not isinstance(min_frames, int) or not isinstance(max_frames, int)):
            raise ValueError("Frame limits must be integers.")

        if min_frames <= 0 or max_frames < min_frames:
            raise ValueError("Invalid frame range.")

        results = []

        for frame_count in range(min_frames, max_frames + 1):
            result = self.simulate_fifo(frame_count)

            results.append({
                "frames": frame_count,
                "page_faults": result["page_faults"]
            })

        anomaly_detected = False

        for previous, current in zip(results, results[1:]):
            if current["page_faults"] > previous["page_faults"]:
                anomaly_detected = True
                break

        return {
            "reference_string": self.reference_string,
            "results": results,
            "anomaly_detected": anomaly_detected
        }
