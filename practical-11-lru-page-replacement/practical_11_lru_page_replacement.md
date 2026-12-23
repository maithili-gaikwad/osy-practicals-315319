# Practical 11: Least Recently Used (LRU) Page Replacement Algorithm

- **Course:** Operating System (315319)
- **Course Outcome:** CO4 — Analyze the Memory Management techniques used by an Operating System
- **LLO 11.1:** Implement Least Recently Used (LRU) Page Replacement algorithm

## 1. Aim
Implement the **Least Recently Used (LRU)** page replacement algorithm in Python, trace frame updates on the syllabus reference string, calculate page faults and hit ratio, and compare LRU against FIFO and Optimal replacement.

---

## 2. Reference String Comparison (3 Frames)
Reference string: `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1` (20 references)

| Algorithm | Page Faults | Page Hits | Hit Ratio | Belady's Anomaly? |
| :--- | :---: | :---: | :---: | :---: |
| FIFO | 15 | 5 | 25.0% | Yes |
| **LRU** | **12** | **8** | **40.0%** | **No (Stack Algorithm)** |
| Optimal | 9 | 11 | 55.0% | No |

---

## 3. Run Program
```bash
python lru_page_replacement.py
```

## 4. Conclusion
LRU leverages temporal locality by evicting the page unused for the longest time, significantly reducing page faults compared to FIFO (12 vs. 15) while remaining completely free from Belady's Anomaly.
