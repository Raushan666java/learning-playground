"""OS — runnable practice: CPU schedulers (FCFS, SJF, SRTF, RR) + Banker's
algorithm. Run:  python os-scheduler.py

Processes are tuples (name, arrival_time, burst_time).
"""


# ------------------------------------------------------------------- FCFS
def fcfs(processes):
    """First Come First Serve — non-preemptive, arrival order."""
    ready = sorted(processes, key=lambda p: p[1])
    completion, time = {}, 0
    for name, arrival, burst in ready:
        time = max(time, arrival)
        time += burst
        completion[name] = time
    return completion


# -------------------------------------------------------------------- SJF
def sjf(processes):
    """Shortest Job First — non-preemptive, pick shortest burst at each step."""
    remaining = {name: (arrival, burst) for name, arrival, burst in processes}
    completion, time, done = {}, 0, set()
    while len(done) < len(processes):
        eligible = [n for n, (a, b) in remaining.items()
                    if n not in done and a <= time]
        if not eligible:
            time = min((a for n, (a, b) in remaining.items() if n not in done))
            continue
        nxt = min(eligible, key=lambda n: remaining[n][1])
        time += remaining[nxt][1]
        completion[nxt] = time
        done.add(nxt)
    return completion


# ------------------------------------------------------------------- SRTF
def srtf(processes):
    """Shortest Remaining Time First — preemptive SJF."""
    remaining = {name: burst for name, _, burst in processes}
    arrivals = {name: arr for name, arr, _ in processes}
    completion, time, done = {}, 0, set()
    while len(done) < len(processes):
        eligible = [n for n in remaining
                    if n not in done and arrivals[n] <= time]
        if not eligible:
            time = min(arrivals[n] for n in remaining if n not in done)
            continue
        nxt = min(eligible, key=lambda n: remaining[n])
        time += 1
        remaining[nxt] -= 1
        if remaining[nxt] == 0:
            completion[nxt] = time
            done.add(nxt)
    return completion


# -------------------------------------------------------------------- RR
def round_robin(processes, quantum):
    """Round Robin — preemptive at quantum expiry, arrival order preserved."""
    remaining = {name: burst for name, _, burst in processes}
    arrivals = {name: arr for name, arr, _ in processes}
    by_arrival = sorted(processes, key=lambda p: p[1])
    completion, queue, arrived, idx = {}, [], set(), 0
    time, done = 0, 0

    def enqueue_up_to(t):
        nonlocal idx
        while idx < len(by_arrival) and by_arrival[idx][1] <= t:
            name = by_arrival[idx][0]
            if name not in arrived:
                arrived.add(name)
                queue.append(name)
            idx += 1

    while done < len(processes):
        enqueue_up_to(time)
        if not queue:
            time = by_arrival[idx][1]
            continue
        name = queue.pop(0)
        run = min(quantum, remaining[name])
        remaining[name] -= run
        time += run
        enqueue_up_to(time)
        if remaining[name] == 0:
            completion[name] = time
            done += 1
        else:
            queue.append(name)
    return completion


# ----------------------------------------------------- metrics & Banker's
def waiting_times(processes, completion):
    arrivals = {name: arr for name, arr, _ in processes}
    bursts = {name: burst for name, _, burst in processes}
    return {n: completion[n] - arrivals[n] - bursts[n] for n in completion}


def avg_waiting(processes, completion):
    waits = waiting_times(processes, completion)
    return sum(waits.values()) / len(waits)


def bankers(available, allocated, max_need):
    """Banker's algorithm — return safe sequence or None if unsafe.
    Inputs are lists of tuples: [(name, (r0, r1, r2)), ...]"""
    work = list(available)
    need = {n: tuple(m[i] - a[i] for i in range(len(work)))
            for n, a in allocated for _ in [0]}
    # need built per process from max_need - allocated
    alloc = {n: a for n, a in allocated}
    need = {n: tuple(m[i] - alloc[n][i] for i in range(len(work)))
            for n, m in max_need}
    finish, seq = set(), []
    while len(seq) < len(alloc):
        progressed = False
        for name in alloc:
            if name in finish:
                continue
            if all(need[name][i] <= work[i] for i in range(len(work))):
                work = [work[i] + alloc[name][i] for i in range(len(work))]
                finish.add(name)
                seq.append(name)
                progressed = True
        if not progressed:
            return None
    return seq


def can_grant(available, allocated, max_need, request_name, request):
    """Test a resource request: grantable (safe) or not."""
    alloc = {n: a for n, a in allocated}
    need = {n: tuple(m[i] - alloc[n][i] for i in range(len(available)))
            for n, m in max_need}
    if any(request[i] > need[request_name][i] for i in range(len(request))):
        return False                                    # exceeds declared need
    if any(request[i] > available[i] for i in range(len(request))):
        return False                                    # not enough resources
    new_avail = [available[i] - request[i] for i in range(len(request))]
    new_alloc = {n: (alloc[n][0] + (request[0] if n == request_name else 0),
                     alloc[n][1] + (request[1] if n == request_name else 0),
                     alloc[n][2] + (request[2] if n == request_name else 0))
                 for n in alloc}
    return bankers(new_avail, list(new_alloc.items()), max_need) is not None


# ================================================================== TESTS
P = [("P1", 0, 5), ("P2", 1, 3), ("P3", 2, 3), ("P4", 3, 1)]


def test_fcfs():
    comp = fcfs(P)
    assert comp == {"P1": 5, "P2": 8, "P3": 11, "P4": 12}
    assert avg_waiting(P, comp) == 4.5
    print("FCFS OK")


def test_sjf():
    comp = sjf(P)
    assert comp == {"P1": 5, "P4": 6, "P2": 9, "P3": 12}
    assert avg_waiting(P, comp) == 3.5
    print("SJF OK")


def test_srtf():
    comp = srtf(P)
    assert comp == {"P4": 4, "P2": 6, "P3": 9, "P1": 13}
    assert avg_waiting(P, comp) == 3.5
    print("SRTF OK")


def test_rr():
    comp = round_robin(P, quantum=2)
    assert comp == {"P4": 9, "P2": 11, "P3": 13, "P1": 14}
    assert avg_waiting(P, comp) == 8.75
    print("Round Robin OK")


def test_bankers():
    available = (3, 3, 2)
    allocated = [("P0", (0, 1, 0)), ("P1", (2, 0, 0)), ("P2", (3, 0, 2)),
                 ("P3", (2, 1, 1)), ("P4", (0, 0, 2))]
    max_need = [("P0", (7, 5, 3)), ("P1", (3, 2, 2)), ("P2", (9, 0, 2)),
                ("P3", (2, 2, 2)), ("P4", (4, 3, 3))]
    seq = bankers(available, allocated, max_need)
    assert seq is not None and seq[0] in ("P1", "P3")
    assert can_grant(available, allocated, max_need, "P1", (1, 0, 2)) is True
    assert can_grant(available, allocated, max_need, "P0", (0, 2, 0)) is False
    assert can_grant(available, allocated, max_need, "P0", (8, 0, 0)) is False
    print(f"Banker's OK (safe sequence starts with {seq[0]})")


if __name__ == "__main__":
    test_fcfs()
    test_sjf()
    test_srtf()
    test_rr()
    test_bankers()
    print("\nALL TESTS PASSED")
