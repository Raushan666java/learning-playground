"""
Python Advanced — Decorators, Generators, Context Managers, Asyncio, OOP, Exceptions, Type Hinting
"""
import asyncio
import time
import functools
from contextlib import contextmanager
from typing import TypedDict, Literal, Union, Optional, Protocol
from dataclasses import dataclass

# ============================================================
# 1. DECORATORS
# ============================================================

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timer] {func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

def retry(max_attempts=3, delay=0.5):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    print(f"[retry] {func.__name__} failed (attempt {attempt+1}): {e}, retrying...")
                    time.sleep(delay)
            return None
        return wrapper
    return decorator

class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.calls = 0
    def __call__(self, *args, **kwargs):
        self.calls += 1
        print(f"[CountCalls] {self.func.__name__} called {self.calls} times")
        return self.func(*args, **kwargs)


@timer
@CountCalls
def slow_add(a, b):
    time.sleep(0.1)
    return a + b


# ============================================================
# 2. GENERATORS
# ============================================================

def fibonacci(limit):
    a, b = 0, 1
    for _ in range(limit):
        yield a
        a, b = b, a + b

def interactive_counter():
    i = 0
    while True:
        command = yield i
        if command == "reset":
            i = 0
        elif command == "increment":
            i += 1
        else:
            i = i

gen_sq = (x * x for x in range(10))


# ============================================================
# 3. CONTEXT MANAGERS
# ============================================================

class FileManaged:
    def __init__(self, filename, mode="r"):
        self.filename = filename
        self.mode = mode
        self.file = None
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()

@contextmanager
def time_block(label):
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    print(f"[time_block] {label}: {elapsed:.4f}s")


# ============================================================
# 4. ASYNCIO
# ============================================================

async def fetch_data(name, delay):
    await asyncio.sleep(delay)
    return f"Data from {name}"

async def fetch_all():
    tasks = [
        asyncio.create_task(fetch_data("API-1", 0.2)),
        asyncio.create_task(fetch_data("API-2", 0.3)),
        asyncio.create_task(fetch_data("API-3", 0.1)),
    ]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    return results

async def run_with_timeout(coro, timeout=1.0):
    try:
        result = await asyncio.wait_for(coro, timeout=timeout)
        return result
    except asyncio.TimeoutError:
        return "TIMEOUT"


# ============================================================
# 5. OOP — Inheritance, Abstract Base Classes, Dataclasses
# ============================================================

from abc import ABC, abstractmethod

class Model(ABC):
    @abstractmethod
    def train(self, X, y): ...
    @abstractmethod
    def predict(self, X): ...

@dataclass
class HyperParameters:
    learning_rate: float = 0.01
    epochs: int = 100
    batch_size: int = 32

class LinearModel(Model):
    def __init__(self, hparams: HyperParameters):
        self.hparams = hparams
        self.coef_ = None
    def train(self, X, y):
        print(f"Training with lr={self.hparams.learning_rate}, epochs={self.hparams.epochs}")
        self.coef_ = [0.5, 1.0]
    def predict(self, X):
        return [sum(c * x for c, x in zip(self.coef_, row)) for row in X]


# ============================================================
# 6. EXCEPTION HANDLING
# ============================================================

class ModelNotTrainedError(Exception): pass
class DataValidationError(Exception):
    def __init__(self, message, field=None):
        self.field = field
        super().__init__(message)

def validate_data(data):
    if not data:
        raise DataValidationError("Empty dataset", field="data")
    if any(v is None for v in data):
        raise DataValidationError("Missing values in data", field="values")
    return True

def safe_predict(model, X):
    try:
        return model.predict(X)
    except ModelNotTrainedError:
        return [0.0] * len(X)
    except DataValidationError as e:
        print(f"Validation error on {e.field}: {e}")
        return []
    except Exception as e:
        print(f"Unexpected error: {e}")
        return []
    finally:
        print("[safe_predict] completed")


# ============================================================
# 7. TYPE HINTING — TypedDict, Literal, Union, Optional, Protocol
# ============================================================

class TrainingMetrics(TypedDict):
    accuracy: float
    loss: float
    epoch: int

Status = Literal["idle", "training", "evaluating", "deployed"]

class Evaluatable(Protocol):
    def evaluate(self, X, y) -> dict: ...

class ModelCard(TypedDict):
    name: str
    version: str
    status: Status
    metrics: Optional[TrainingMetrics]
    framework: Union[str, None]


# ============================================================
# MAIN — Run all examples
# ============================================================

if __name__ == "__main__":
    print("=" * 55)
    print("  Python Advanced Features Demo")
    print("=" * 55)

    # Decorators
    print("\n--- Decorators ---")
    result = slow_add(3, 4)
    print(f"slow_add(3,4) = {result}")
    result = slow_add(5, 6)
    print(f"slow_add(5,6) = {result}")

    @retry(max_attempts=3, delay=0.1)
    def unstable_api():
        if random.random() < 0.7:
            raise ConnectionError("API unavailable")
        return "response"

    import random
    try:
        print(f"unstable_api() = {unstable_api()}")
    except ConnectionError:
        print("unstable_api() failed after all retries")

    # Generators
    print("\n--- Generators ---")
    fib = fibonacci(10)
    print(f"Fibonacci: {list(fib)}")
    print(f"Generator expression sum: {sum(gen_sq)}")

    counter = interactive_counter()
    next(counter)
    print(f"Counter: {counter.send('increment')}")
    print(f"Counter: {counter.send('increment')}")
    print(f"Counter: {counter.send('reset')}")

    # Context Managers
    print("\n--- Context Managers ---")
    with time_block("demo block"):
        time.sleep(0.05)
        print("  inside context manager")

    # Asyncio
    print("\n--- Asyncio ---")
    results = asyncio.run(fetch_all())
    print(f"Gathered results: {results}")
    timeout_result = asyncio.run(run_with_timeout(fetch_data("slow-api", 2.0), timeout=0.5))
    print(f"Timeout result: {timeout_result}")

    # OOP
    print("\n--- OOP ---")
    hp = HyperParameters(learning_rate=0.001, epochs=50)
    model = LinearModel(hp)
    model.train([[1, 2], [3, 4]], [3, 7])
    print(f"Predictions: {model.predict([[5, 6]])}")

    # Exceptions
    print("\n--- Exceptions ---")
    try:
        validate_data([None, 1, 2])
    except DataValidationError as e:
        print(f"Caught: {e}")
    safe_predict(model, [[1, 2]])

    # Type Hinting (illustration)
    print("\n--- Type Hinting (static check) ---")
    card: ModelCard = {
        "name": "linear-v1",
        "version": "1.0.0",
        "status": "deployed",
        "metrics": {"accuracy": 0.95, "loss": 0.05, "epoch": 50},
        "framework": "sklearn",
    }
    print(f"Model card: {card['name']} v{card['version']} [{card['status']}]")
