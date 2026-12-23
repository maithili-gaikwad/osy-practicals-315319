# Practical 05: Shortest Job First (SJF) CPU Scheduling Algorithm

- **Course:** Operating System (315319)
- **Course Outcome:** CO3 — Implement various CPU Scheduling algorithms and evaluate their effectiveness
- **LLO 5.1:** Implement Shortest Job First (SJF) Scheduling algorithm

## 1. Aim
Implement both **Non-Preemptive SJF** and **Preemptive SJF (SRTN — Shortest Remaining Time Next)** CPU scheduling algorithms in Python to compute Completion Time, Turnaround Time, Waiting Time, and Gantt charts for $n$ processes.

---

## 2. Sample Input (Non-Preemptive SJF)

| Process | Arrival Time (AT) | Burst Time (BT) | Completion Time (CT) | Turnaround Time (TAT) | Waiting Time (WT) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| P1 | 0 | 6 | 6 | 6 | 0 |
| P2 | 1 | 8 | 24 | 23 | 15 |
| P3 | 2 | 7 | 16 | 14 | 7 |
| P4 | 3 | 3 | 9 | 6 | 3 |

- **Non-Preemptive SJF Gantt:** `| P1 (0-6) | P4 (6-9) | P3 (9-16) | P2 (16-24) |`
- **Average Turnaround Time:** `12.25` | **Average Waiting Time:** `6.25`

---

## 3. Run Program
```bash
python sjf_scheduling.py
```

## 4. Conclusion
SJF achieves the minimum possible average waiting time among non-preemptive schedulers for a given set of processes, while its preemptive variant (SRTN) further reduces waiting time when shorter processes arrive dynamically.
