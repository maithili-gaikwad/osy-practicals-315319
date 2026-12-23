def allocate_memory(block_sizes, process_sizes, strategy):
    strategy = strategy.strip().lower()
    if strategy not in ("first_fit", "best_fit", "worst_fit"):
        raise ValueError("Strategy must be first_fit, best_fit, or worst_fit")

    blocks = [
        {"block_id": i + 1, "original_size": int(sz), "remaining_size": int(sz), "processes": []}
        for i, sz in enumerate(block_sizes)
    ]

    allocations = []
    for idx, proc_size in enumerate(process_sizes):
        p_size = int(proc_size)
        p_name = f"P{idx + 1}"
        chosen = None

        for b in blocks:
            if b["remaining_size"] < p_size:
                continue
            if strategy == "first_fit":
                chosen = b
                break
            if strategy == "best_fit":
                if chosen is None or b["remaining_size"] < chosen["remaining_size"]:
                    chosen = b
            elif strategy == "worst_fit":
                if chosen is None or b["remaining_size"] > chosen["remaining_size"]:
                    chosen = b

        if chosen is not None:
            chosen["remaining_size"] -= p_size
            chosen["processes"].append({"process": p_name, "size": p_size})
            allocations.append({
                "process": p_name,
                "size": p_size,
                "block_id": chosen["block_id"],
                "allocated": True,
                "block_remaining_after": chosen["remaining_size"],
            })
        else:
            allocations.append({
                "process": p_name,
                "size": p_size,
                "block_id": None,
                "allocated": False,
                "block_remaining_after": None,
            })

    total_memory = sum(b["original_size"] for b in blocks)
    used_memory = sum(a["size"] for a in allocations if a["allocated"])
    free_memory = total_memory - used_memory
    allocated_count = sum(1 for a in allocations if a["allocated"])
    unallocated_count = len(allocations) - allocated_count

    internal_frag = sum(b["remaining_size"] for b in blocks if len(b["processes"]) > 0)
    unallocated_min = min((a["size"] for a in allocations if not a["allocated"]), default=None)
    external_frag = free_memory if (unallocated_min is not None and free_memory >= unallocated_min) else 0
    utilization_pct = round((used_memory / total_memory) * 100.0, 2) if total_memory > 0 else 0.0

    return {
        "strategy": strategy,
        "total_memory_kb": total_memory,
        "used_memory_kb": used_memory,
        "free_memory_kb": free_memory,
        "utilization_percent": utilization_pct,
        "allocated_count": allocated_count,
        "unallocated_count": unallocated_count,
        "internal_fragmentation_kb": internal_frag,
        "external_fragmentation_kb": external_frag,
        "allocations": allocations,
        "blocks": blocks,
    }


def compare_all_strategies(block_sizes, process_sizes):
    results = {}
    for strat in ("first_fit", "best_fit", "worst_fit"):
        results[strat] = allocate_memory(block_sizes, process_sizes, strat)

    ranking = sorted(
        results.values(),
        key=lambda r: (-r["allocated_count"], -r["utilization_percent"], r["internal_fragmentation_kb"]),
    )
    return {
        "input_blocks_kb": [int(x) for x in block_sizes],
        "input_processes_kb": [int(x) for x in process_sizes],
        "best_strategy": ranking[0]["strategy"],
        "results": results,
    }


def main():
    default_blocks = [100, 500, 200, 300, 600]
    default_processes = [212, 417, 112, 426]
    comparison = compare_all_strategies(default_blocks, default_processes)

    print("=== MEMORY ALLOCATION STRATEGIES COMPARISON ===")
    print(f"Memory Blocks (KB) : {comparison['input_blocks_kb']}")
    print(f"Process Sizes (KB) : {comparison['input_processes_kb']}\n")
    print(f"{'Strategy':<12} | {'Allocated':<10} | {'Used(KB)':<9} | {'Util%':<7} | {'IntFrag':<8} | {'ExtFrag':<8}")
    print("-" * 68)
    for name in ("first_fit", "best_fit", "worst_fit"):
        r = comparison["results"][name]
        print(
            f"{name:<12} | {r['allocated_count']}/{len(default_processes):<8} | "
            f"{r['used_memory_kb']:<9} | {r['utilization_percent']:<7.2f} | "
            f"{r['internal_fragmentation_kb']:<8} | {r['external_fragmentation_kb']:<8}"
        )
    print(f"\nRecommended Strategy for Workload: {comparison['best_strategy']}")


if __name__ == "__main__":
    main()
