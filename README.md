# Virtual Memory Management Simulator

**Course:** OS200 – Operating Systems  
**Project:** Virtual Memory Management Simulator  
**Language:** Python  
**Interface:** Tkinter with Matplotlib

## 1. Project Overview

The Virtual Memory Management Simulator is an interactive educational application designed to demonstrate important operating system memory-management concepts.

It allows users to explore virtual address translation, Translation Lookaside Buffer (TLB) operations, page replacement algorithms, and Belady's Anomaly through step-by-step simulations and graphical visualizations.

## 2. Main Modules

### Module 1: Paging and TLB Simulation
- Demonstrates virtual-to-physical address translation.
- Calculates page numbers and offsets.
- Simulates TLB hits and misses.
- Demonstrates page faults.
- Displays translation statistics.

### Module 2: Page Replacement Algorithms
Implements four page replacement algorithms:
- First-In, First-Out (FIFO)
- Least Recently Used (LRU)
- Optimal Page Replacement
- Clock (Second-Chance)

Features include:
- Step-by-step frame updates.
- Page hit and page fault tracking.
- Comparison of algorithm performance.
- Graphical presentation of results.
- CSV and JSON reference-string loading.

### Module 3: Belady's Anomaly
- Simulates FIFO page replacement with different frame counts.
- Displays page faults for each frame configuration.
- Detects Belady's Anomaly.
- Presents results using a graphical chart.

## 3. Technologies Used

- Python
- Tkinter
- Matplotlib
- NumPy
- JSON and CSV

## 4. Project Requirements

- Python 3.10 or later
- pip package manager

## 5. Installation

Open a terminal in the project directory and install the dependencies:

```bash
pip install -r requirements.txt
```

## 6. Running the Application

From the project root directory, execute:

```bash
python main.py
```

The graphical application will open. Use the navigation panel to access the Dashboard and the three simulation modules.

## 7. Running the Tests

Run the complete automated test suite:

```bash
python -m unittest discover -s tests -v
```

The tests cover paging and TLB translation, page replacement algorithms, Belady's Anomaly, and CSV/JSON input loading.

## 8. Input Files

Sample input files are available in:

`data/inputs/`

Supported formats:
- JSON files containing a `reference_string` array.
- CSV files containing a `page` column.

Users can also enter reference strings directly in the application.

## 9. Project Structure

```text
OS200_Virtual_Memory_Simulator/
│
├── core/
│   ├── config.py
│   └── input_loader.py
│
├── modules/
│   ├── paging_tlb.py
│   ├── page_replacement.py
│   └── belady_anomaly.py
│
├── data/
│   ├── inputs/
│   └── outputs/
│
├── tests/
│   ├── test_paging.py
│   ├── test_replacement.py
│   ├── test_belady.py
│   └── test_input_loader.py
│
├── ui/
├── assets/
├── docs/
├── main.py
└── requirements.txt
```

## 10. Testing Status

The project currently contains 23 automated unit tests. All 23 tests passed in the latest full test run.

## 11. Team Contributions

Complete this section with the actual names, student index numbers, and responsibilities of each group member.

- Member 1: [Full name and index number] – [Module/responsibility]
- Member 2: [Full name and index number] – [Module/responsibility]
- Member 3: [Full name and index number] – [Module/responsibility]

## 12. AI Assistance Declaration

AI tools were used as learning and development assistance during the project. The team reviewed, tested, and evaluated the implementation and should be prepared to explain the algorithms, source code, and simulation results.

## 13. Conclusion

The Virtual Memory Management Simulator provides an interactive way to understand key virtual memory concepts. Through simulations, algorithm comparisons, automated testing, and graphical visualizations, it demonstrates how operating systems manage memory and handle page replacement.