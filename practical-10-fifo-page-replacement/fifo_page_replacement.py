def simulate_fifo(pages, capacity):
    frames = []
    pointer = 0
    faults = 0
    hits = 0
    trace = []

    for page in pages:
        if page in frames:
            hits += 1
            status = "HIT"
        else:
            faults += 1
            status = "FAULT"
            if len(frames) < capacity:
                frames.append(page)
            else:
                frames[pointer] = page
                pointer = (pointer + 1) % capacity
        trace.append((page, list(frames), status))

    return faults, hits, trace


def main():
    ref_string = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    capacity = 3
    faults, hits, trace = simulate_fifo(ref_string, capacity)

    print(f"=== FIFO PAGE REPLACEMENT (Frames = {capacity}) ===")
    print(f"{'Step':<4} | {'Page':<4} | {'Frames':<15} | Status")
    print("-" * 38)
    for idx, (page, frames, status) in enumerate(trace, start=1):
        print(f"{idx:<4} | {page:<4} | {str(frames):<15} | {status}")

    total = len(ref_string)
    print(f"\nTotal References : {total}")
    print(f"Total Page Faults: {faults} ({(faults / total) * 100:.1f}%)")
    print(f"Total Page Hits  : {hits} ({(hits / total) * 100:.1f}%)")

    belady_ref = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    f3, _, _ = simulate_fifo(belady_ref, 3)
    f4, _, _ = simulate_fifo(belady_ref, 4)
    print(f"\nBelady's Anomaly Check -> 3 Frames: {f3} faults | 4 Frames: {f4} faults")


if __name__ == "__main__":
    main()
