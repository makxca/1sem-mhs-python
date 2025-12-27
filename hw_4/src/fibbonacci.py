import time
import threading
import multiprocessing


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def run_fibonacci(n, result_list=None, index=None):
    result = fibonacci(n)
    if result_list is not None and index is not None:
        result_list[index] = result
    return result


def sync(n, num_runs=10):
    print(f"sync")
    
    start_time = time.time()
    results = []
    
    for i in range(num_runs):
        print(f"sync {i+1}/{num_runs}")
        result = fibonacci(n)
        results.append(result)
    
    end_time = time.time()
    total_time = end_time - start_time
    
    print(f"Total time {total_time:.4f} s")
    
    return total_time


def run_threading(n, num_runs=10):
    print(f"threading")
    
    threads = []
    results = [None] * num_runs
    
    start_time = time.time()
    
    for i in range(num_runs):
        thread = threading.Thread(target=run_fibonacci, args=(n, results, i))
        threads.append(thread)
        thread.start()
        print(f"Thread {i+1}/{num_runs} started")
    
    for i, thread in enumerate(threads):
        thread.join()
        print(f"Thread {i+1}/{num_runs} stopped")
    
    end_time = time.time()
    total_time = end_time - start_time
    
    print(f"Total time: {total_time:.4f} s")
    
    return total_time


def run_multiprocessing(n, num_runs=10):
    print(f"multiprocessing")
    
    processes = []
    manager = multiprocessing.Manager()
    results = manager.list([None] * num_runs)
    
    start_time = time.time()
    
    for i in range(num_runs):
        process = multiprocessing.Process(target=run_fibonacci, args=(n, results, i))
        processes.append(process)
        process.start()
        print(f"Process {i+1}/{num_runs} started")
    
    for i, process in enumerate(processes):
        process.join()
        print(f"Process {i+1}/{num_runs} ended")
    
    end_time = time.time()
    total_time = end_time - start_time
    
    print(f"Total time: {total_time:.4f} s")
    
    return total_time


def solve(n=35, num_runs=10):
    print(f"n = {n}")
    print(f"num_runs: {num_runs}")
    
    sync_time = sync(n, num_runs)
    thread_time = run_threading(n, num_runs)
    process_time = run_multiprocessing(n, num_runs)
    
    print()
    print(f"sync:     {sync_time:.4f} s (base)")
    print(f"threading:        {thread_time:.4f} s (x{sync_time/thread_time:.2f})")
    print(f"multiprocessing: {process_time:.4f} s (x{sync_time/process_time:.2f})")

if __name__ == '__main__':
    solve(n=35, num_runs=10)
