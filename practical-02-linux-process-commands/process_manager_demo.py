import os
import subprocess
import sys
import time


def main():
    print("=== LINUX PROCESS LIFECYCLE & SIGNAL CONTROL DEMO ===")
    print(f"Parent Process PID: {os.getpid()}")

    worker_short = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(0.3)"])
    worker_long = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(5)"])

    print(f"Spawned worker_short PID={worker_short.pid} (state=RUNNING/SLEEPING)")
    print(f"Spawned worker_long  PID={worker_long.pid} (state=RUNNING/SLEEPING)")

    exit_short = worker_short.wait(timeout=3)
    print(f"wait() -> worker_short PID={worker_short.pid} finished naturally (exit={exit_short})")

    worker_long.terminate()
    exit_long = worker_long.wait(timeout=3)
    print(f"kill/terminate() -> worker_long PID={worker_long.pid} stopped (exit={exit_long})")

    jobs = [
        {"pid": 1042, "cmd": "backup_worker", "nice": 10, "state": "S (Background)"},
        {"pid": 1055, "cmd": "realtime_sync", "nice": -5, "state": "R (Running)"},
        {"pid": 1061, "cmd": "log_archiver", "nice": 15, "state": "T (Stopped -> bg)"},
    ]
    print("\n=== PRIORITY (NICE / RENICE) ORDERING ===")
    for job in sorted(jobs, key=lambda j: j["nice"]):
        print(f"  PID: {job['pid']} | Nice: {job['nice']:>3} | State: {job['state']:<18} | Cmd: {job['cmd']}")


if __name__ == "__main__":
    main()
