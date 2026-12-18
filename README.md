# Virtual Memory Management Simulator

**Course:** OS200 – Operating Systems  
**University:** Valley View University  
**Project:** Virtual Memory Management Simulator  
**Option:** 3 – Virtual Memory Simulator  
**Language:** Python  
**Interface:** Tkinter with Matplotlib  
**Developer:** Gbede Alfred  
**Student ID:** 225CS02000325  
**GitHub Username:** Godcares1  

---

## 1. Project Overview

The Virtual Memory Management Simulator is an interactive educational application developed to demonstrate important operating system memory-management concepts.

The application allows users to explore virtual address translation, Translation Lookaside Buffer (TLB) operations, page replacement algorithms, and Belady's Anomaly through step-by-step simulations, performance comparisons, and graphical visualizations.

The project was completed individually with permission from the lecturer.

## 2. Main Modules

### Module 1: Paging and TLB Simulation

This module demonstrates how an operating system translates virtual addresses into physical addresses using paging and a Translation Lookaside Buffer.

Features include:
- Virtual-to-physical address translation.
- Calculation of page numbers and offsets.
- Simulation of TLB hits and misses.
- Demonstration of page faults.
- Display of translation statistics.

### Module 2: Page Replacement Algorithms

This module implements four major page replacement algorithms:

- First-In, First-Out (FIFO).
- Least Recently Used (LRU).
- Optimal Page Replacement.
- Clock (Second-Chance).

Features include:
- Step-by-step frame updates.
- Page hit and page fault tracking.
- Comparison of algorithm performance.
- Graphical presentation of simulation results.
- CSV and JSON reference-string loading.

### Module 3: Belady's Anomaly

This module demonstrates Belady's Anomaly using the FIFO page replacement algorithm.

Features include:
- Simulation using different frame counts.
- Calculation of page faults for each frame configuration.
- Detection of Belady's Anomaly.
- Graphical presentation of page faults against frame counts.

## 3. Technologies Used

The following technologies and tools were used:

- **Python:** Main programming language.
- **Tkinter:** Graphical user interface.
- **Matplotlib:** Charts and graphical visualizations.
- **NumPy:** Numerical operations and supporting calculations.
- **JSON:** Structured input data.
- **CSV:** Comma-separated input data.
- **Unittest:** Automated software testing.
- **Git and GitHub:** Version control and project hosting.

## 4. System Requirements

The application requires:

- Python 3.10 or later.
- pip package manager.
- A computer capable of running Python and Tkinter.
- Required Python dependencies listed in `requirements.txt`.

## 5. Installation

Follow these steps to install and prepare the application.

**Step 1: Clone the repository**

```bash
git clone https://github.com/Godcares1/OS200-Virtual-Memory-Simulator.git
```

**Step 2: Enter the project directory**

```bash
cd OS200-Virtual-Memory-Simulator
```

**Step 3: Install the required dependencies**

```bash
pip install -r requirements.txt
```

## 6. Running the Application

From the project root directory, execute:

```bash
python main.py
```

The graphical application will open.

Users can navigate through the main dashboard to access the Paging and TLB, Page Replacement, and Belady's Anomaly modules.

## 7. Running the Tests

To execute the complete automated test suite, run:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Paging and TLB address translation.
- Page replacement algorithms.
- Belady's Anomaly.
- CSV and JSON input loading.

The tests verify the correctness of the simulation logic, input validation, and expected algorithm results.

## 8. Input Files

The project includes sample input files in:

`data/inputs/`

Supported input formats include:

- **JSON:** Files containing a `reference_string` array.
- **CSV:** Files containing a `page` column.

Users can also enter reference strings directly through the application interface.

The input files support testing with normal reference strings and edge cases.

## 9. Project Structure

The project is organised into modules to separate simulation logic, user interface components, input handling, and automated tests.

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

The project contains **38 automated unit tests** covering the three virtual memory modules and input loading functionality.

The test distribution is:

| Test Area | Number of Tests |
|---|---:|
| Belady's Anomaly | 11 |
| Input Loader | 5 |
| Paging and TLB | 10 |
| Page Replacement | 12 |
| **Total** | **38** |

All 38 tests passed in the latest full test run.

Additional validation included Python syntax compilation and dependency checks.

## 11. Individual Project Contribution

**Developer:** Gbede Alfred  
**Student ID:** 225CS02000325  
**GitHub Username:** Godcares1  

The project was completed individually with permission from the lecturer.

The developer was responsible for the implementation, testing, integration, and documentation of all three modules.

The individual contributions included:

1. **Paging and Address Translation with TLB:** Implementation of virtual address translation, page number and offset calculations, TLB hits, TLB misses, and page fault handling.

2. **Page Replacement Algorithms:** Implementation and testing of FIFO, LRU, Optimal, and Clock page replacement algorithms, including step-by-step frame updates and performance comparisons.

3. **Belady's Anomaly:** Implementation of FIFO simulations using different frame counts, page fault calculations, anomaly detection, and graphical visualization.

Additional work included input handling, graphical interface development, automated testing, project integration, documentation, and GitHub version control.

## 12. AI Assistance Declaration

AI tools were used as learning and development assistance during the project.

The assistance included explanations of operating system concepts, programming guidance, debugging support, and documentation preparation.

The developer reviewed, tested, and evaluated the implementation and takes responsibility for understanding and explaining the algorithms, source code, and simulation results.

## 13. Conclusion

The Virtual Memory Management Simulator provides an interactive educational platform for understanding important virtual memory management concepts.

Through paging and TLB translation, page replacement algorithms, and Belady's Anomaly simulations, the application demonstrates how operating systems manage memory and handle page replacement.

The use of graphical visualizations, configurable simulation parameters, external input files, and automated unit tests makes the simulator useful for learning, experimentation, and evaluating virtual memory management techniques.

---

**Repository:** https://github.com/Godcares1/OS200-Virtual-Memory-Simulator