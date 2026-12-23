def schedule_fcfs(processes):
    ordered = sorted(processes, key=lambda p: (p["at"], p["pid"]))
    time_now = 0
    gantt = []
    results = []

    for proc in ordered:
        if time_now < proc["at"]:
            gantt.append(("IDLE", time_now, proc["at"]))
            time_now = proc["at"]
        start = time_now
        ct = start + proc["bt"]
        tat = ct - proc["at"]
        wt = tat - proc["bt"]
        time_now = ct
        gantt.append((proc["pid"], start, ct))
        results.append({**proc, "ct": ct, "tat": tat, "wt": wt})

    avg_tat = sum(r["tat"] for r in results) / len(results)
    avg_wt = sum(r["wt"] for r in results) / len(results)
    return results, gantt, avg_tat, avg_wt


def main():
    sample = [
        {"pid": "P1", "at": 0, "bt": 5},
        {"pid": "P2", "at": 1, "bt": 3},
        {"pid": "P3", "at": 2, "bt": 8},
        {"pid": "P4", "at": 3, "bt": 6},
    ]
    rows, gantt, avg_tat, avg_wt = schedule_fcfs(sample)

    print("=== FCFS CPU SCHEDULING ===")
    print("Gantt Chart:", " | ".join(f"{p} ({s}-{e})" for p, s, e in gantt))
    print(f"\n{'PID':<5} | {'AT':<4} | {'BT':<4} | {'CT':<4} | {'TAT':<4} | {'WT':<4}")
    print("-" * 40)
    for r in rows:
        print(f"{r['pid']:<5} | {r['at']:<4} | {r['bt']:<4} | {r['ct']:<4} | {r['tat']:<4} | {r['wt']:<4}")
    print(f"\nAverage Turnaround Time : {avg_tat:.2f}")
    print(f"Average Waiting Time    : {avg_wt:.2f}")


if __name__ == "__main__":
    main()
