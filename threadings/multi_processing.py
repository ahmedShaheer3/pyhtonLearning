from multiprocessing import Process
import time



def cpu_heavy(name):
    print(f" Process {name} starting......!")
    total = 0
    for i in range(50_000_000):
        total = total + i
    print(f"   Prces {name} finished......!")


if __name__ == "__main__":
    # Sequential
    print("Running SEQUENTIALLY...")
    start = time.time()
    cpu_heavy("A")
    cpu_heavy("B")
    print(f"Sequential: {time.time() - start:.2f}s")

    # Multiprocessing — true parallelism
    print("\nRunning with MULTIPROCESSING...")
    start = time.time()
    p1 = Process(target=cpu_heavy, args=("A",))
    p2 = Process(target=cpu_heavy, args=("B",))
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    print(f"Multiprocessing: {time.time() - start:.2f}s")

    print("\nMultiprocessing should be ~2x faster!")
    print("Each process has its OWN GIL on a SEPARATE core")

    # Step 1: You run python3 multi_processing.py
    # → __name__ = "__main__"
    # → creates Process p1
    # → p1.start() spawns a NEW Python interpreter

    # Step 2: New interpreter imports multi_processing.py to find cpu_heavy
    # → __name__ = "multi_processing" (NOT "__main__")
    # → BUT the Process creation code runs AGAIN at module level!
    # → creates ANOTHER Process
    # → THAT process spawns ANOTHER interpreter
    # → which imports the file AGAIN
    # → creates ANOTHER Process...
    # → INFINITE LOOP OF PROCESSES! 💥