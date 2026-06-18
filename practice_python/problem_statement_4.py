import threading
# Q4: Thread-Safe Counter
# Write a Counter class that:

# Has increment(), decrement(), and reset() methods
# Is thread-safe (multiple threads can use it safely)
# value as a @property returning current count
# Raises ValueError if count goes below 0

# Test it with 10 threads each calling increment() 1000 times — final value should always be exactly 10,000:
# pythoncounter = Counter()

# threads = [threading.Thread(target=lambda: [counter.increment() for _ in range(1000)]) for _ in range(10)]
# for t in threads: t.start()
# for t in threads: t.join()

# print(counter.value)  # always 10,000


class Counter:
    def __init__(self, count=0):
        self._count = count
        self._lock = threading.Lock()   # lock lives inside the class

    def increment(self):
        with self._lock:
            self._count += 1

    def decrement(self):
        with self._lock:
            if self._count <= 0:
                raise ValueError("Count cannot go below 0")
            self._count -= 1

    def reset(self):
        with self._lock:
            self._count = 0

    @property
    def value(self):
        return self._count   # just returns, no validation here

counter = Counter()
threads = [
    threading.Thread(
        target=lambda: [counter.increment() for _ in range(1000)]
    )
    for _ in range(10)
]

for t in threads: t.start()
for t in threads: t.join()

print(counter.value)   # always 10,000