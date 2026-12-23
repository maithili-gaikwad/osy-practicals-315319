def priority_non_preemptive(processes):
    remaining = [dict(p) for p in processes]
    time_now = 0
    gantt = []
    done = []

    while remaining:
        ready = [p for p in remaining if p["at"] <= time_now]
        if not ready:
            next_at = min(p["at"] for p in remaining)
            gantt.append(("IDLE", time_now, next_at))
            time_now = next_at
            continue
        chosen = min(ready, key=lambda p: (p["priority"], p["at"], p["pid"]))
        remaining.remove(chosen)
        start = time_now
        ct = start + chosen["bt"]
        tat = ct - chosen["at"]
        wt = tat - chosen["bt"]
        time_now = ct
        gantt.append((chosen["pid"], start, ct))
        done.append({**chosen, "ct": ct, "tat": tat, "wt": wt})

    done.sort(key=lambda p: p["pid"])
    avg_tat = sum(r["tat"] for r in done) / len(done)
    avg_wt = sum(r["wt"] for r in done) / len(done)
    return done, gantt, avg_tat, avg_wt


def priority_preemptive(processes):
    procs = [{**p, "rem": p["bt"], "ct": 0} for p in processes]
    n = len(procs)
    completed = 0
    time_now = 0
    gantt = []

    while completed < n:
        ready = [p for p in procs if p["at"] <= time_now and p["rem"] > 0]
        if not ready:
            time_now += 1
            continue
        chosen = min(ready, key=lambda p: (p["priority"], p["at"], p["pid"]))
        if gantt and gantt[-1][0] == chosen["pid"] and gantt[-1][2] == time_now:
            gantt[-1] = (chosen["pid"], gantt[-1][1], time_now + 1)
        else:
            gantt.append((chosen["pid"], time_now, time_now + 1))
        chosen["rem"] -= 1
        time_now += 1
        if chosen["rem"] == 0:
            chosen["ct"] = time_now
            completed += 1

    results = []
    for p in sorted(procs, key=lambda x: x["pid"]):
        tat = p["ct"] - p["at"]
        wt = tat - p["bt"]
        results.append({
            "pid": p["pid"],
            "at": p["at"],
            "bt": p["bt"],
            "priority": p["priority"],
            "ct": p["ct"],
            "tat": tat,
            "wt": wt,
        })
    avg_tat = sum(r["tat"] for r in results) / len(results)
    avg_wt = sum(r["wt"] for r in results) / len(results)
    return results, gantt, avg_tat, avg_wt


def print_result(title, rows, gantt, avg_tat, avg_wt):
    print(f"=== {title} ===")
    print("Gantt Chart:", " | ".join(f"{p} ({s}-{e})" for p, s, e in gantt))
    print(f"{'PID':<5} | {'AT':<4} | {'BT':<4} | {'PRIO':<4} | {'CT':<4} | {'TAT':<4} | {'WT':<4}")
    print("-" * 48)
    for r in rows:
        print(
            f"{r['pid']:<5} | {r['at']:<4} | {r['bt']:<4} | {r['priority']:<4} | "
            f"{r['ct']:<4} | {r['tat']:<4} | {r['wt']:<4}"
        )
    print(f"Average TAT: {avg_tat:.2f} | Average WT: {avg_wt:.2f}\n")


def main():
    sample = [
        {"pid": "P1", "at": 0, "bt": 7, "priority": 3},
        {"pid": "P2", "at": 1, "bt": 4, "priority": 1},
        {"pid": "P3", "at": 2, "bt": 6, "priority": 2},
        {"pid": "P4", "at": 3, "bt": 5, "priority": 4},
    ]
    print_result("PRIORITY SCHEDULING (NON-PREEMPTIVE)", *priority_non_preemptive(sample))
    print_result("PRIORITY SCHEDULING (PREEMPTIVE)", *priority_preemptive(sample))


if __name__ == "__main__":
    main()
