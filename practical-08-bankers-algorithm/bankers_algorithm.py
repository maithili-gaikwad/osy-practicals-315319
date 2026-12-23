def compute_need(max_matrix, alloc_matrix):
    return [
        [max_matrix[i][j] - alloc_matrix[i][j] for j in range(len(max_matrix[0]))]
        for i in range(len(max_matrix))
    ]


def is_safe_state(available, alloc_matrix, need_matrix):
    n = len(alloc_matrix)
    m = len(available)
    work = list(available)
    finish = [False] * n
    safe_seq = []

    while len(safe_seq) < n:
        progressed = False
        for i in range(n):
            if not finish[i] and all(need_matrix[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += alloc_matrix[i][j]
                finish[i] = True
                safe_seq.append(f"P{i}")
                progressed = True
        if not progressed:
            return False, []
    return True, safe_seq


def request_resources(pid_index, req, available, alloc_matrix, max_matrix):
    need = compute_need(max_matrix, alloc_matrix)
    m = len(available)

    if any(req[j] > need[pid_index][j] for j in range(m)):
        return False, "Request exceeds declared maximum claim (Need)", []
    if any(req[j] > available[j] for j in range(m)):
        return False, "Insufficient available resources; process must wait", []

    new_avail = [available[j] - req[j] for j in range(m)]
    new_alloc = [list(row) for row in alloc_matrix]
    for j in range(m):
        new_alloc[pid_index][j] += req[j]
    new_need = compute_need(max_matrix, new_alloc)

    safe, seq = is_safe_state(new_avail, new_alloc, new_need)
    if safe:
        return True, "Request GRANTED (resulting state is SAFE)", seq
    return False, "Request DENIED (would lead to UNSAFE state)", []


def main():
    available = [3, 3, 2]
    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2],
    ]
    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3],
    ]
    need = compute_need(maximum, allocation)

    print("=== BANKER'S ALGORITHM - INITIAL STATE ===")
    print(f"{'Proc':<5} | {'Allocation':<12} | {'Max':<12} | {'Need':<12}")
    print("-" * 50)
    for i in range(len(allocation)):
        print(f"P{i:<4} | {str(allocation[i]):<12} | {str(maximum[i]):<12} | {str(need[i]):<12}")
    print(f"Available: {available}")

    safe, seq = is_safe_state(available, allocation, need)
    print(f"Initial State Safe? {safe} | Safe Sequence: {' -> '.join(seq)}")

    print("\n=== RESOURCE REQUEST TESTS ===")
    granted1, msg1, seq1 = request_resources(1, [1, 0, 2], available, allocation, maximum)
    print(f"P1 requests [1, 0, 2]: {msg1} | Seq: {' -> '.join(seq1)}")

    if granted1:
        available = [available[j] - [1, 0, 2][j] for j in range(3)]
        allocation[1] = [allocation[1][j] + [1, 0, 2][j] for j in range(3)]

    granted2, msg2, seq2 = request_resources(0, [0, 2, 0], available, allocation, maximum)
    print(f"P0 requests [0, 2, 0]: {msg2} | Seq: {' -> '.join(seq2) if seq2 else 'None'}")


if __name__ == "__main__":
    main()
