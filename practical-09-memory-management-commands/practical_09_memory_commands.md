# Practical 09: Linux Memory Management Commands (`df`, `free`, `vmstat`, `/proc/meminfo`, `htop`)

- **Course:** Operating System (315319)
- **Course Outcome:** CO4 — Analyze the Memory Management techniques used by an Operating System
- **LLO 9.1:** Execute memory management commands

## 1. Aim
Monitor physical RAM, swap utilization, virtual memory paging activity, filesystem disk blocks, and per-process memory consumption using Linux commands (`df`, `free`, `vmstat`, `/proc/meminfo`, `htop`) and a cross-platform Python memory inspector (`memory_inspector.py`).

---

## 2. Memory & Storage Commands Summary

| Command | Example Usage | Metrics Reported |
| :--- | :--- | :--- |
| `free` | `free -h` | Total, used, free, shared, buff/cache, and available RAM & swap space |
| `df` | `df -hT` | Mounted filesystem sizes, used/available disk blocks, usage %, and mount points |
| `vmstat` | `vmstat 1 5` | Runnable processes, swap-in (`si`)/swap-out (`so`), block I/O, interrupts, context switches |
| `cat /proc/meminfo` | `head -n 15 /proc/meminfo` | Direct kernel memory counters (`MemTotal`, `MemFree`, `MemAvailable`, `Buffers`, `Cached`, `SwapTotal`) |
| `htop` | `htop` | Interactive color-coded CPU, RAM, swap bars and sortable per-process `VIRT`, `RES`, `SHR` columns |

---

## 3. Execution

### Linux Shell Script
```bash
bash memory_commands.sh
```

### Cross-Platform Python Memory & Disk Inspector
Reads `/proc/meminfo` on Linux or Windows `GlobalMemoryStatusEx` via `ctypes`, plus filesystem block statistics via `shutil.disk_usage`:

```bash
python memory_inspector.py
```

## 4. Conclusion
Combining `free`, `/proc/meminfo`, `vmstat`, `df`, and `htop` gives complete visibility into physical RAM allocation, kernel page cache, swap pressure, and mounted disk utilization.
