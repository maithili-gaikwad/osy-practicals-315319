# Practical 02: Linux Process Management Commands (`top`, `ps`, `kill`, `wait`, `sleep`, `nice`, `renice`, `bg`, `fg`)

- **Course:** Operating System (315319)
- **Course Outcome:** CO2 — Describe the different aspects of Process Management in an Operating System
- **LLO 2.1:** Execute process related commands

## 1. Aim
Execute and analyze Linux process monitoring, scheduling priority, job control, and termination commands (`ps`, `top`, `sleep`, `wait`, `kill`, `nice`, `renice`, `bg`, `fg`).

---

## 2. Process Commands Reference

| Command | Syntax Example | Function |
| :--- | :--- | :--- |
| `ps` | `ps -ef` / `ps aux` | Displays static snapshot of active processes, PIDs, PPIDs, CPU/MEM usage, and state |
| `top` | `top -b -n 1` | Dynamic real-time view of CPU load, running/sleeping tasks, and memory usage |
| `sleep` | `sleep 10 &` | Suspends execution for a specified duration (useful for background job testing) |
| `wait` | `wait $PID` | Blocks shell until specified background child process terminates |
| `kill` | `kill -15 <PID>` / `kill -9 <PID>` | Sends signal (`SIGTERM` graceful stop or `SIGKILL` forced termination) to a process |
| `nice` | `nice -n 10 sleep 20 &` | Starts a process with an adjusted scheduling niceness (`-20` highest to `+19` lowest priority) |
| `renice` | `renice -n 15 -p <PID>` | Changes priority (niceness) of an already running process |
| `bg` / `fg` | `Ctrl+Z`, `bg %1`, `fg %1` | Resumes a suspended job in the background (`bg`) or brings it back to foreground (`fg`) |

---

## 3. Process State Transitions

```mermaid
stateDiagram-v2
    [*] --> New
    New --> Ready : Admitted
    Ready --> Running : Scheduler Dispatch
    Running --> Ready : Interrupt / Quantum Expired
    Running --> Waiting : I/O or Event Wait (sleep)
    Waiting --> Ready : Event Complete
    Running --> Terminated : exit() or kill
    Terminated --> [*]
```

---

## 4. Execution

### Linux Shell Script
```bash
bash process_commands.sh
```

### Cross-Platform Python Process Lifecycle Demonstration
```bash
python process_manager_demo.py
```

## 5. Conclusion
Process commands provide full control over task inspection (`ps`, `top`), priority tuning (`nice`, `renice`), background/foreground job management (`bg`, `fg`, `wait`), and clean signal termination (`kill`).
