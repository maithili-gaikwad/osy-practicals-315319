# Practical 01: Linux System Calls (`fork`, `exec`, `getpid`, `pipe`, `exit`, `open`, `close`, `stat`, `uname`)

- **Course:** Operating System (315319)
- **Course Outcome:** CO1 — Explain the services and components of an Operating System
- **LLO 1.1:** Execute the system call commands

## 1. Aim
Demonstrate core POSIX / Linux system calls for process control (`fork()`, `exec()`, `getpid()`, `wait()`, `_exit()`), inter-process communication (`pipe()`), file management (`open()`, `write()`, `read()`, `close()`, `stat()`), and system information (`uname()`).

---

## 2. System Calls Summary

| System Call | Category | Header (C) | Purpose |
| :--- | :--- | :--- | :--- |
| `fork()` | Process Control | `<unistd.h>` | Creates a new child process duplicating the calling process |
| `execvp()` | Process Control | `<unistd.h>` | Replaces the current process image with a new program |
| `getpid()` / `getppid()` | Process Control | `<unistd.h>` | Returns the calling process ID / parent process ID |
| `_exit()` / `exit()` | Process Control | `<unistd.h>` | Terminates a process and returns exit status to parent |
| `pipe()` | IPC | `<unistd.h>` | Creates a unidirectional kernel data channel (`fd[0]` read, `fd[1]` write) |
| `open()` / `close()` | File Management | `<fcntl.h>`, `<unistd.h>` | Opens a file descriptor with flags and releases it when finished |
| `stat()` | File Management | `<sys/stat.h>` | Retrieves file metadata (size, inode, permissions, timestamps) |
| `uname()` | System Info | `<sys/utsname.h>` | Returns OS name, node hostname, kernel release, and architecture |

---

## 3. Execution

### Compile and Run on Linux (C Implementation)
```bash
gcc system_calls_linux.c -o system_calls_linux
./system_calls_linux
```

### Run Cross-Platform Python System Call Wrapper
```bash
python system_calls_demo.py
```

## 4. Conclusion
System calls form the controlled kernel boundary through which user-space programs create processes, communicate across pipes, inspect OS metadata, and perform low-level file descriptor I/O.
