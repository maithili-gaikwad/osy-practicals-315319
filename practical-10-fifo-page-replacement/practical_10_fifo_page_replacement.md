# Practical 10: First In First Out (FIFO) Page Replacement Algorithm

- **Course:** Operating System (315319)
- **Course Outcome:** CO4 — Analyze the Memory Management techniques used by an Operating System
- **LLO 10.1:** Implement First In First Out (FIFO) Page Replacement algorithm

## 1. Aim
Implement the **First In First Out (FIFO)** page replacement algorithm in Python to trace frame states step by step, calculate total **Page Faults**, **Page Hits**, **Hit Ratio**, and **Fault Ratio**, and demonstrate **Belady's Anomaly**.

---

## 2. Reference String Evaluated (From Syllabus Section VII)
- **Reference String:** `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1` (20 references)
- **Number of Frames:** `3`
- **Total Page Faults (FIFO, 3 frames):** `15`
- **Total Page Hits:** `5` (`25.0%` Hit Ratio, `75.0%` Fault Ratio)

### Belady's Anomaly Verification
Using reference string `1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5`:
- With **3 frames:** `9` page faults
- With **4 frames:** `10` page faults (increasing frames actually increases page faults under FIFO)

---

## 3. Run Program
```bash
python fifo_page_replacement.py
```

## 4. Conclusion
FIFO is simple to implement using a circular pointer or queue, but it ignores page access frequency and recency and is susceptible to Belady's Anomaly.
