# Practical 03: Inter-Process Communication (IPC) — Messaging & Shared Memory

- **Course:** Operating System (315319)
- **Course Outcome:** CO2 — Describe the different aspects of Process Management in an Operating System
- **LLO 3.1:** Execute message passing and shared memory commands

## 1. Aim
1. Execute Linux multi-user messaging commands (`who`, `cat`, `wall`, `write`, `mesg`).
2. Inspect System V IPC facilities (shared memory segments, message queues, semaphores) using `ipcs`, and demonstrate real Inter-Process Communication using Python Shared Memory and Message Queues (`ipc_shared_memory_demo.py`).

---

## 2. Part A: Logged-in User Messaging Commands

| Command | Example | Purpose |
| :--- | :--- | :--- |
| `who` | `who -T` | Lists currently logged-in users, their terminal (`pts/0`), login time, and message status (`+`/`-`) |
| `mesg` | `mesg y` / `mesg n` | Enables or disables incoming terminal messages from other users |
| `write` | `write student pts/1` | Opens a direct 1-to-1 text message stream to a specific logged-in user's terminal |
| `wall` | `echo "Lab ends in 5 min" \| wall` | Broadcasts a message simultaneously to all logged-in terminals |
| `cat` | `cat notice.txt \| wall` | Reads message content from a file and pipes it into `write` or `wall` |

## 3. Part B: Shared Memory Inspection (`ipcs`)

| Command | Output Description |
| :--- | :--- |
| `ipcs -m` | Lists all active Shared Memory segments (`shmid`, `owner`, `perms`, `bytes`, `nattch` attached processes) |
| `ipcs -m -p` | Displays creator PID (`cpid`) and last-operation PID (`lpid`) attached to each shared memory segment |
| `ipcs -q` | Lists active System V message queues |
| `ipcs -s` | Lists active semaphore arrays |

---

## 4. Execution

### Linux Shell Script
```bash
bash ipc_commands.sh
```

### Cross-Platform Shared Memory & Message Passing Demo
Demonstrates real OS-backed `multiprocessing.shared_memory.SharedMemory` between producer and consumer processes alongside a message-passing `Queue`:

```bash
python ipc_shared_memory_demo.py
```

## 5. Conclusion
Message passing (`write`, `wall`, queues) simplifies explicit synchronization across isolated address spaces, whereas shared memory (`ipcs -m`, `SharedMemory`) delivers high-throughput zero-copy data exchange between cooperating processes.
