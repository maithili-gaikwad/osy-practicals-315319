from collections import OrderedDict


def simulate_lru(pages, capacity):
    cache = OrderedDict()
    faults = 0
    hits = 0
    trace = []

    for page in pages:
        if page in cache:
            hits += 1
            cache.move_to_end(page)
            status = "HIT"
        else:
            faults += 1
            status = "FAULT"
            if len(cache) >= capacity:
                cache.popitem(last=False)
            cache[page] = True
        trace.append((page, list(cache.keys()), status))

    return faults, hits, trace


def simulate_optimal(pages, capacity):
    frames = []
    faults = 0
    for i, page in enumerate(pages):
        if page in frames:
            continue
        faults += 1
        if len(frames) < capacity:
            frames.append(page)
        else:
            future = pages[i + 1 :]
            farthest_idx = -1
            victim = frames[0]
            for f in frames:
                if f not in future:
                    victim = f
                    break
                next_pos = future.index(f)
                if next_pos > farthest_idx:
                    farthest_idx = next_pos
                    victim = f
            frames[frames.index(victim)] = page
    return faults


def main():
    ref_string = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    capacity = 3
    faults, hits, trace = simulate_lru(ref_string, capacity)
    opt_faults = simulate_optimal(ref_string, capacity)

    print(f"=== LRU PAGE REPLACEMENT (Frames = {capacity}) ===")
    print(f"{'Step':<4} | {'Page':<4} | {'Frames (LRU->MRU)':<18} | Status")
    print("-" * 42)
    for idx, (page, frames, status) in enumerate(trace, start=1):
        print(f"{idx:<4} | {page:<4} | {str(frames):<18} | {status}")

    total = len(ref_string)
    print(f"\nTotal References  : {total}")
    print(f"LRU Page Faults   : {faults} ({(faults / total) * 100:.1f}%)")
    print(f"LRU Page Hits     : {hits} ({(hits / total) * 100:.1f}%)")
    print(f"Optimal Benchmark : {opt_faults} faults ({((total - opt_faults) / total) * 100:.1f}% hit ratio)")


if __name__ == "__main__":
    main()
