from collections import deque


def schedule_round_robin(processes, quantum):
    ordered = sorted([{**p, "rem": p["bt"], "ct": 0} for p in processes], key=lambda p: (p["at"], p["pid"]))
    n = len(ordered)
    ready = deque()
    gantt = []
    time_now = 0
    idx = 0
    completed = 0

    while completed < n:
        while idx < n and ordered[idx]["at"] <= time_now:
            ready.append(ordered[idx])
            idx += 1

        if not ready:
            next_at = ordered[idx]["at"]
            gantt.append(("IDLE", time_now, next_at))
            time_now = next_at
            continue

        proc = ready.popleft()
        run_for = min(quantum, proc["rem"])
        start = time_now
        time_now += run_for
        proc["rem"] -= run_for
        gantt.append((proc["pid"], start, time_now))

        while idx < n and ordered[idx]["at"] <= time_now:
            ready.append(ordered[idx])
            idx += 1

        if proc["rem"] > 0:
            ready.append(proc)
        else:
            proc["ct"] = time_now
            completed += 1

    rows = []
    for p in sorted(ordered, key=lambda x: x["pid"]):
        tat = p["ct"] - p["at"]
        wt = tat - p["bt"]
        rows.append({"pid": p["pid"], "at": p["at"], "bt": p["bt"], "ct": p["ct"], "tat": tat, "wt": wt})
    avg_tat = sum(r["tat"] for r in rows) / n
    avg_wt = sum(r["wt"] for r in rows) / n
    return rows, gantt, avg_tat, avg_wt


def main():
    sample = [
        {"pid": "P1", "at": 0, "bt": 5},
        {"pid": "P2", "at": 1, "bt": 4},
        {"pid": "P3", "at": 2, "bt": 2},
        {"pid": "P4", "at": 4, "bt": 1},
    ]
    quantum = 2
    rows, gantt, avg_tat, avg_wt = schedule_round_robin(sample, quantum)

    print(f"=== ROUND ROBIN CPU SCHEDULING (Quantum = {quantum}) ===")
    print("Gantt Chart:", " | ".join(f"{p} ({s}-{e})" for p, s, e in gantt))
    print(f"\n{'PID':<5} | {'AT':<4} | {'BT':<4} | {'CT':<4} | {'TAT':<4} | {'WT':<4}")
    print("-" * 40)
    for r in rows:
        print(f"{r['pid']:<5} | {r['at']:<4} | {r['bt']:<4} | {r['ct']:<4} | {r['tat']:<4} | {r['wt']:<4}")
    print(f"\nAverage Turnaround Time : {avg_tat:.2f}")
    print(f"Average Waiting Time    : {avg_wt:.2f}")


if __name__ == "__main__":
    main()
