# Practical 07: Round Robin (RR) CPU Scheduling Algorithm

- **Course:** Operating System (315319)
- **Course Outcome:** CO3 — Implement various CPU Scheduling algorithms and evaluate their effectiveness
- **LLO 7.1:** Implement Round Robin (RR) Scheduling algorithm

## 1. Aim
Implement the **Round Robin (RR)** preemptive time-sharing CPU scheduling algorithm with a configurable **Time Quantum ($q$)** to compute Completion Time, Turnaround Time, Waiting Time, Context Switches, and Gantt chart.

---

## 2. Algorithm Highlights
- Ready processes are maintained in a FIFO queue (`collections.deque`).
- Each dispatched process executes for $\min(\text{remaining burst}, q)$ units.
- Newly arriving processes during the quantum are enqueued before the preempted process is re-appended to the tail of the ready queue.
- Choice of $q$: Very small $q$ increases context-switch overhead; very large $q$ degenerates Round Robin into FCFS.

---

## 3. Run Program
```bash
python round_robin_scheduling.py
```

## 4. Conclusion
Round Robin provides fair CPU sharing and bounded response time for interactive time-shared operating systems without starving any ready process.
