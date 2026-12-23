from multiprocessing import Process, Queue
from multiprocessing.shared_memory import SharedMemory


def consumer_shared_memory(shm_name, data_len, reply_queue):
    existing = SharedMemory(name=shm_name)
    try:
        raw = bytes(existing.buf[:data_len]).decode("utf-8")
        reply_queue.put(f"Consumer read from SharedMemory ({shm_name}): {raw}")
    finally:
        existing.close()


def main():
    payload = b"OSY 315319 Shared Memory Segment Data"
    shm = SharedMemory(create=True, size=64)
    reply_queue = Queue()
    try:
        shm.buf[: len(payload)] = payload
        print(f"=== PART A: SHARED MEMORY IPC (Segment={shm.name}, Size={shm.size}B) ===")
        proc = Process(target=consumer_shared_memory, args=(shm.name, len(payload), reply_queue))
        proc.start()
        proc.join(timeout=5)

        print(f"=== PART B: MESSAGE PASSING QUEUE ===")
        print(" ", reply_queue.get(timeout=5))
    finally:
        shm.close()
        shm.unlink()


if __name__ == "__main__":
    main()
