"""
Project: Virtual Memory Management Simulator
Course: OS200 - Operating Systems
Module 2: Page Replacement Algorithms

Implements FIFO, LRU, Optimal and Clock page replacement.
"""

class PageReplacementSimulator:

    def __init__(self, reference_string, frame_count):
        if isinstance(frame_count, bool) or not isinstance(frame_count, int) or frame_count <= 0:
            raise ValueError("Frame count must be a positive integer.")

        if not isinstance(reference_string, (list, tuple)) or not reference_string:
            raise ValueError("Reference string must be a non-empty list or tuple.")

        if any(isinstance(page, bool) or not isinstance(page, int) or page < 0
               for page in reference_string):
            raise ValueError("Page references must be non-negative integers.")

        self.reference_string = list(reference_string)
        self.frame_count = frame_count

    def simulate(self, algorithm):
        if not isinstance(algorithm, str):
            raise ValueError("Algorithm must be a string.")

        algorithm = algorithm.upper()

        if algorithm not in ("FIFO", "LRU", "OPTIMAL", "CLOCK"):
            raise ValueError("Unsupported page replacement algorithm.")

        frames = []
        history = []
        faults = 0
        hits = 0

        if algorithm == "FIFO":
            pointer = 0

        elif algorithm == "LRU":
            last_used = {}

        elif algorithm == "CLOCK":
            pointer = 0
            reference_bits = []

        for index, page in enumerate(self.reference_string):

            hit = page in frames

            if hit:
                hits += 1

                if algorithm == "LRU":
                    last_used[page] = index

                elif algorithm == "CLOCK":
                    reference_bits[frames.index(page)] = 1

            else:
                faults += 1

                if len(frames) < self.frame_count:
                    frames.append(page)

                    if algorithm == "CLOCK":
                        reference_bits.append(1)

                else:
                    if algorithm == "FIFO":
                        frames[pointer] = page
                        pointer = (pointer + 1) % self.frame_count

                    elif algorithm == "LRU":
                        victim = min(
                            frames,
                            key=lambda item: last_used[item]
                        )
                        position = frames.index(victim)
                        frames[position] = page
                        del last_used[victim]

                    elif algorithm == "OPTIMAL":
                        future = self.reference_string[index + 1:]

                        def next_use(item):
                            return future.index(item) if item in future else float("inf")

                        victim = max(frames, key=next_use)
                        position = frames.index(victim)
                        frames[position] = page

                    elif algorithm == "CLOCK":
                        while reference_bits[pointer] == 1:
                            reference_bits[pointer] = 0
                            pointer = (pointer + 1) % self.frame_count

                        frames[pointer] = page
                        reference_bits[pointer] = 1
                        pointer = (pointer + 1) % self.frame_count

            if algorithm == "LRU":
                last_used[page] = index

            history.append({
                "step": index + 1,
                "page": page,
                "frames": frames.copy(),
                "status": "HIT" if hit else "FAULT",
                "page_faults": faults,
                "hits": hits
            })

        total = len(self.reference_string)

        return {
            "algorithm": algorithm,
            "reference_string": self.reference_string,
            "frame_count": self.frame_count,
            "history": history,
            "page_faults": faults,
            "hits": hits,
            "hit_rate": round(hits / total * 100, 2),
            "fault_rate": round(faults / total * 100, 2)
        }

    def compare_algorithms(self):
        results = {}

        for algorithm in ("FIFO", "LRU", "OPTIMAL", "CLOCK"):
            results[algorithm] = self.simulate(algorithm)

        return results