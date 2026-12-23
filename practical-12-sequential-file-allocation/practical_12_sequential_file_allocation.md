# Practical 12: Sequential (Contiguous) File Allocation Method

- **Course:** Operating System (315319)
- **Course Outcome:** CO5 — Apply techniques for effective File Management in an Operating System
- **LLO 12.1:** Implement sequential file allocation method

## 1. Aim
Implement the **Sequential (Contiguous) File Allocation** method in Python using a simulated disk block bitmap, supporting file creation, bounds and collision checking, directory table maintenance (`Filename`, `Start Block`, `Length`, `Block Range`), file deletion, and external fragmentation reporting.

---

## 2. How Contiguous (Sequential) Allocation Works
- Each file occupies a single uninterrupted sequence of disk blocks from `start_block` to `start_block + length - 1`.
- **Advantages:** Fast sequential and direct ($O(1)$) access with minimal disk head seek time.
- **Disadvantages:** Suffers from external fragmentation after repeated deletions and makes dynamic file growth difficult without relocation.

---

## 3. Run Program
```bash
python sequential_file_allocation.py
```

## 4. Conclusion
Sequential file allocation optimizes read throughput by keeping file blocks contiguous, while demonstrating how deletion holes create external fragmentation when new files exceed the largest contiguous free span.
