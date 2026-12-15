"""
Practice 3: Race Condition & Lock Demonstration
Shows race condition happening and how locks fix it.
"""
import threading
import time


class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1


class SafeCounter:
    def __init__(self):
        self.value = 0
        self.lock = threading.Lock()

    def increment(self):
        with self.lock:
            self.value += 1


def unsafe_increment(counter: Counter, n: int):
    for _ in range(n):
        counter.increment()


def safe_increment(counter: SafeCounter, n: int):
    for _ in range(n):
        counter.increment()


def demo_race_condition():
    print("=== RACE CONDITION DEMO ===")
    counter = Counter()
    n_increments = 100_000
    n_threads = 10

    threads = [
        threading.Thread(target=unsafe_increment, args=(counter, n_increments))
        for _ in range(n_threads)
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    expected = n_increments * n_threads
    print(f"Expected: {expected}")
    print(f"Actual:   {counter.value}")
    print(f"Lost:     {expected - counter.value} increments")
    print()


def demo_lock_fix():
    print("=== LOCK FIX DEMO ===")
    counter = SafeCounter()
    n_increments = 100_000
    n_threads = 10

    threads = [
        threading.Thread(target=safe_increment, args=(counter, n_increments))
        for _ in range(n_threads)
    ]

    for t in threads:
        t.start()
    for t in threads:
        t.join()

    expected = n_increments * n_threads
    print(f"Expected: {expected}")
    print(f"Actual:   {counter.value}")
    print(f"Lost:     {expected - counter.value} increments")
    print()


def demo_deadlock():
    print("=== DEADLOCK SCENARIO (won't actually deadlock in 2s) ===")
    lock_a = threading.Lock()
    lock_b = threading.Lock()

    def thread1():
        with lock_a:
            print("Thread 1: acquired lock_a")
            time.sleep(0.1)
            # Would deadlock if thread2 holds lock_b
            with lock_b:
                print("Thread 1: acquired lock_b")

    def thread2():
        with lock_b:
            print("Thread 2: acquired lock_b")
            time.sleep(0.1)
            with lock_a:
                print("Thread 2: acquired lock_a")

    t1 = threading.Thread(target=thread1)
    t2 = threading.Thread(target=thread2)
    t1.start()
    t2.start()
    t1.join(timeout=2)
    t2.join(timeout=2)

    if t1.is_alive() or t2.is_alive():
        print("DEADLOCK DETECTED (timed out)")
        print("Fix: always acquire locks in the same order")
    else:
        print("No deadlock (lucky ordering)")
    print()


if __name__ == "__main__":
    demo_race_condition()
    demo_lock_fix()
    demo_deadlock()
