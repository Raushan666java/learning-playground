"""Python Advanced — runnable practice: decorators, generators, context managers,
async, memory, MRO. Run:  python python-advanced.py"""

import asyncio
import copy
import functools
import time


# ---------------------------------------------------------------- Decorators
def counter(fn):
    """Stateful decorator: counts calls."""
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return fn(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


@counter
def hello():
    return "hi"


def retry(times=3):
    """Decorator with arguments."""
    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for _ in range(times - 1):
                try:
                    return fn(*args, **kwargs)
                except ValueError:
                    pass
            return fn(*args, **kwargs)
        return wrapper
    return deco


attempts = 0


@retry(times=3)
def flaky():
    global attempts
    attempts += 1
    if attempts < 2:
        raise ValueError("fail")
    return "success"


class CallableCounter:
    """Class-based decorator (implements __call__)."""
    def __init__(self, fn):
        self.fn = fn
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.fn(*args, **kwargs)


@CallableCounter
def double(x):
    return x * 2


# ------------------------------------------------------------- Generators
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def flatten(nested):
    for item in nested:
        if isinstance(item, (list, tuple)):
            yield from flatten(item)          # yield from delegates
        else:
            yield item


def read_chunks(data, size=3):
    for i in range(0, len(data), size):
        yield data[i:i + size]


# ------------------------------------------------------ Context managers
class Timer:
    def __init__(self, label="block"):
        self.label = label

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        elapsed = time.perf_counter() - self.start
        print(f"{self.label}: {elapsed * 1000:.2f} ms")
        return False


from contextlib import contextmanager


@contextmanager
def suppress_negative():
    try:
        yield
    except ValueError:
        print("suppressed")


# ---------------------------------------------------------------- asyncio
async def fetch(name, delay):
    await asyncio.sleep(delay)
    return f"data-{name}"


async def main_gather():
    results = await asyncio.gather(fetch("a", 0.01), fetch("b", 0.02))
    return results


# ------------------------------------------------------ memory & identity
def default_arg_trap(items, memo=None):
    if memo is None:
        memo = []
    memo.extend(items)
    return memo


# -------------------------------------------------------------------- MRO
class A:
    def who(self):
        return "A"


class B(A):
    def who(self):
        return "B"


class C(A):
    def who(self):
        return "C"


class D(B, C):
    pass


# ------------------------------------------------------------------- misc
@functools.lru_cache(maxsize=None)
def fib_cached(n):
    if n < 2:
        return n
    return fib_cached(n - 1) + fib_cached(n - 2)


from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: float
    y: float


class Slotted:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x, self.y = x, y


class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("negative balance")
        self._balance = amount


# ================================================================== TESTS
def test_decorators():
    hello(); hello(); hello()
    assert hello.calls == 3
    assert hello.__name__ == "hello"            # functools.wraps preserved
    assert flaky() == "success"                  # retried, succeeded on 2nd try
    assert attempts == 2
    assert double(5) == 10
    assert double.calls == 1
    print("decorators OK")


def test_generators():
    fib = fibonacci()
    assert [next(fib) for _ in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    assert list(flatten([1, [2, [3, 4]], 5])) == [1, 2, 3, 4, 5]
    assert list(read_chunks("abcdefg", 3)) == ["abc", "def", "g"]
    print("generators OK")


def test_context_managers():
    with Timer("sleep"):
        time.sleep(0.01)
    with suppress_negative():
        raise ValueError("caught by contextmanager")
    print("context managers OK")


def test_async():
    results = asyncio.run(main_gather())
    assert results == ["data-a", "data-b"]
    print("asyncio OK")


def test_memory():
    assert default_arg_trap([1]) == [1]
    assert default_arg_trap([2]) == [2]          # trap avoided, no shared list
    a = [[1, 2], [3]]
    b = copy.copy(a)
    c = copy.deepcopy(a)
    assert a[0] is b[0]                           # shallow: inner shared
    assert a[0] is not c[0]                       # deep: inner copied
    assert fib_cached(30) == 832040
    p = Point(1.5, 2.5)
    assert p == Point(1.5, 2.5)                   # dataclass __eq__
    assert p.x == 1.5                             # frozen: immutable
    s = Slotted(1, 2)
    assert s.x == 1
    try:
        s.z = 3
        assert False, "slots should block new attributes"
    except AttributeError:
        pass
    acc = Account("Raushan", 100)
    acc.balance = 150
    try:
        acc.balance = -5
        assert False, "setter must reject negative"
    except ValueError:
        pass
    print("memory & identity OK")


def test_mro():
    assert D.mro() == [D, B, C, A, object]
    assert D().who() == "B"
    assert C.mro() == [C, A, object]
    print("MRO OK")


def test_misc():
    assert Point(2, 3) == Point(2, 3)
    print("misc OK")


if __name__ == "__main__":
    test_decorators()
    test_generators()
    test_context_managers()
    test_async()
    test_memory()
    test_mro()
    test_misc()
    print("\nALL TESTS PASSED")
