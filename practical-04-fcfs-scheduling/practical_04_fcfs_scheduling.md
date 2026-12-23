# Practical 04: First Come First Serve (FCFS) CPU Scheduling Algorithm

- **Course:** Operating System (315319)
- **Course Outcome:** CO3 — Implement various CPU Scheduling algorithms and evaluate their effectiveness
- **LLO 4.1:** Implement First Come First Serve (FCFS) Scheduling algorithm

## 1. Aim
Implement the **First Come First Serve (FCFS)** non-preemptive CPU scheduling algorithm in Python to generate the execution Gantt chart and compute Completion Time (CT), Turnaround Time (TAT), Waiting Time (WT), Average TAT, and Average WT for $n$ processes.

---

## 2. Formulas
- $\text{Completion Time (CT)} = \text{Time at which process finishes execution}$
- $\text{Turnaround Time (TAT)} = \text{CT} - \text{Arrival Time (AT)}$
- $\text{Waiting Time (WT)} = \text{TAT} - \text{Burst Time (BT)}$

---

## 3. Sample Input & Output

| Process | Arrival Time (AT) | Burst Time (BT) | Completion Time (CT) | Turnaround Time (TAT) | Waiting Time (WT) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| P1 | 0 | 5 | 5 | 5 | 0 |
| P2 | 1 | 3 | 8 | 7 | 4 |
| P3 | 2 | 8 | 16 | 14 | 6 |
| P4 | 3 | 6 | 22 | 19 | 13 |

- **Gantt Chart:** `| P1 (0-5) | P2 (5-8) | P3 (8-16) | P4 (16-22) |`
- **Average Turnaround Time:** `11.25`
- **Average Waiting Time:** `5.75`

---

## 4. Run Program
```bash
python fcfs_scheduling.py
```

## 5. Conclusion
FCFS is simple and starvation-free, dispatching processes strictly by arrival order, though long CPU-bound jobs arriving early can cause the Convoy Effect and increase average waiting time.
