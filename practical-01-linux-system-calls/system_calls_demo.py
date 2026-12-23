import os
import platform
import subprocess
import sys
import tempfile


def main():
    u = platform.uname()
    print("=== 1. uname() & getpid() ===")
    print(f"System: {u.system} | Node: {u.node} | Release: {u.release} | Machine: {u.machine}")
    print(f"Current PID: {os.getpid()} | Parent PID: {os.getppid()}")

    print("\n=== 2. open(), write(), read(), close(), stat() ===")
    with tempfile.TemporaryDirectory() as tmpdir:
        filepath = os.path.join(tmpdir, "syscall_test.txt")
        flags = os.O_CREAT | os.O_RDWR | os.O_TRUNC
        fd = os.open(filepath, flags, 0o644)
        payload = b"Operating System 315319 - Low-level File Descriptor I/O\n"
        os.write(fd, payload)
        os.lseek(fd, 0, os.SEEK_SET)
        content = os.read(fd, len(payload))
        os.close(fd)

        st = os.stat(filepath)
        print(f"Read back ({len(content)} bytes): {content.decode('utf-8').strip()}")
        print(f"stat() -> size={st.st_size} bytes, mode={oct(st.st_mode)}, inode={st.st_ino}")

    print("\n=== 3. pipe() & Child Process Execution ===")
    r_fd, w_fd = os.pipe()
    message = b"IPC payload sent through OS pipe()"
    os.write(w_fd, message)
    os.close(w_fd)
    received = os.read(r_fd, 128)
    os.close(r_fd)
    print(f"Pipe received: {received.decode('utf-8')}")

    proc = subprocess.run(
        [sys.executable, "-c", "import os; print('Child PID:', os.getpid())"],
        capture_output=True,
        text=True,
        check=True,
    )
    print(proc.stdout.strip(), "| Exit Code:", proc.returncode)


if __name__ == "__main__":
    main()
