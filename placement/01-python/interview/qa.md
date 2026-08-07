# Python — Interview Q&A

## Q1: How does Python differ from Java or C++?
**A**: Python is dynamically typed and interpreted, enabling faster development but slower execution than compiled languages like C++ or Java. It uses indentation for blocks instead of braces, has first-class functions, and relies on the GIL for thread safety instead of true parallelism.

## Q2: What is the Global Interpreter Lock (GIL)?
**A**: The GIL is a mutex in CPython that prevents multiple threads from executing Python bytecode simultaneously. It simplifies memory management but limits CPU-bound multi-threading—use multiprocessing or asyncio for parallel execution instead.

## Q3: Explain Python decorators with an example.
**A**: A decorator is a function that wraps another function to extend its behavior. For example, `@timer` measures execution time by defining a wrapper that calls `time.time()` before and after the target function, then prints the elapsed time.

## Q4: What's the difference between `__str__` and `__repr__`?
**A**: `__repr__` returns an unambiguous string representation meant for developers (ideally eval-able), while `__str__` returns a readable string for end users. If only `__repr__` is defined, it's used as fallback for `__str__`.

## Q5: How does async/await work in Python?
**A**: `async def` defines a coroutine that can suspend execution using `await` to yield control to the event loop. The event loop (like `asyncio.run()`) schedules coroutines cooperatively, enabling concurrent I/O without threads.

## Q6: What are Python generators and when would you use them?
**A**: Generators are functions with `yield` that produce a sequence lazily, computing values on demand. They're memory-efficient for large datasets—for example, reading a file line by line without loading the whole file into memory.

## Q7: Explain `*args` and `**kwargs`.
**A**: `*args` captures extra positional arguments as a tuple, and `**kwargs` captures extra keyword arguments as a dictionary. They're used for flexible function signatures, like wrapper decorators or forwarding arguments to child functions.

## Q8: What's the difference between a list and a tuple?
**A**: Lists are mutable (can be changed), use `[]`, and support item assignment. Tuples are immutable (cannot be changed), use `()`, and are hashable if all elements are hashable—making them usable as dictionary keys.

## Q9: How does Python manage memory?
**A**: Python uses reference counting and a generational garbage collector (GC). Each object tracks how many references point to it; when the count hits zero, memory is freed. The GC handles circular references that reference counting misses.

## Q10: What are context managers and how do you create one?
**A**: Context managers handle setup and teardown using the `with` statement—like opening a file that auto-closes on exit. You create one by implementing `__enter__` and `__exit__` methods on a class, or by using `@contextmanager` from `contextlib` with a generator.
