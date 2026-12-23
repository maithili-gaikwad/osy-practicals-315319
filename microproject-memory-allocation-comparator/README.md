# Memory Allocation Strategies Comparator (First Fit, Best Fit, Worst Fit)

Micro-project for **Operating System (Course Code: 315319)**, MSBTE Semester 5 (K Scheme).

## Features
- Implements **First Fit**, **Best Fit**, and **Worst Fit** memory partitioning strategies
- Computes memory utilization %, allocated vs. unallocated process counts, internal fragmentation, and external fragmentation
- Visual web dashboard displaying partition utilization bars side by side for custom memory block and process workloads
- Standalone CLI comparator (`allocator.py`) and automated unit/API test suite (`test_allocator.py`)

## Run CLI Comparator
```bash
cd microproject-memory-allocation-comparator
python allocator.py
```

## Run Interactive Web Dashboard
```bash
python server.py
```
Open `http://127.0.0.1:8085` in your browser.

## Run Automated Tests
```bash
python -m unittest test_allocator.py -v
```
