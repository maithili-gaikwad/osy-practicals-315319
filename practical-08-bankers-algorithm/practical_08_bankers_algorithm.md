# Practical 08: Banker's Algorithm for Deadlock Avoidance

- **Course:** Operating System (315319)
- **Course Outcome:** CO3 — Implement various CPU Scheduling algorithms and evaluate their effectiveness
- **LLO 8.1:** Implement Banker's algorithm for deadlock avoidance

## 1. Aim
Implement Dijkstra's **Banker's Algorithm** in Python—including the **Need Matrix**, **Safety Algorithm**, and **Resource-Request Algorithm**—to verify system safe states and dynamically grant or deny process resource requests.

---

## 2. System State Snapshot (5 Processes: `P0–P4`, 3 Resource Types: `A, B, C`)

| Process | Allocation (`A B C`) | Max (`A B C`) | Need (`Max - Alloc`) |
| :---: | :---: | :---: | :---: |
| P0 | `0 1 0` | `7 5 3` | `7 4 3` |
| P1 | `2 0 0` | `3 2 2` | `1 2 2` |
| P2 | `3 0 2` | `9 0 2` | `6 0 0` |
| P3 | `2 1 1` | `2 2 2` | `0 1 1` |
| P4 | `0 0 2` | `4 3 3` | `4 3 1` |

- **Initial Available Vector:** `[3, 3, 2]`
- **Safe Sequence Computed:** `P1 → P3 → P4 → P0 → P2`
- **Request Test 1 (`P1` requests `[1, 0, 2]`):** Granted safely (new safe sequence `P1 → P3 → P4 → P0 → P2`).
- **Request Test 2 (`P0` requests `[0, 2, 0]` after Request 1):** Denied because granting would leave the system in an unsafe state.

---

## 3. Run Program
```bash
python bankers_algorithm.py
```

## 4. Conclusion
Banker's Algorithm prevents deadlocks proactively by simulating every incoming resource allocation and approving it only when at least one complete safe execution sequence remains guaranteed.
