# Practical 06: Priority CPU Scheduling Algorithm

- **Course:** Operating System (315319)
- **Course Outcome:** CO3 — Implement various CPU Scheduling algorithms and evaluate their effectiveness
- **LLO 6.1:** Implement Priority Scheduling algorithm

## 1. Aim
Implement the **Priority CPU Scheduling** algorithm (Non-Preemptive and Preemptive, where a lower numeric priority value represents higher scheduling priority) in Python to calculate Turnaround Time, Waiting Time, and Gantt charts.

---

## 2. Priority Convention
- Priority `1` = Highest Priority, Priority `4` = Lowest Priority
- Tie-breaking: Earlier Arrival Time, then Process ID
- Starvation of low-priority processes in real OS kernels is prevented via **Aging** (gradually increasing priority of waiting processes).

---

## 3. Run Program
```bash
python priority_scheduling.py
```

## 4. Conclusion
Priority scheduling ensures latency-sensitive system and real-time processes execute ahead of background batch tasks, with preemptive priority immediately dispatching newly arrived higher-priority jobs.
