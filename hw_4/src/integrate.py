import math
import time
import os
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def integrate_chunk(f, a, b, n_iter):
    acc = 0
    step = (b - a) / n_iter
    for i in range(n_iter):
        acc += f(a + i * step) * step
    return acc


def integrate_chunk_wrap(args):
    return integrate_chunk(*args)


def integrate(f, a, b, *, n_jobs=1, n_iter=10000000, executor_type='thread'):
    if n_jobs == 1:
        return integrate_chunk(f, a, b, n_iter)
    
    chunk_size = n_iter // n_jobs
    chunks = []
    
    for i in range(n_jobs):
        start = a + i * (b - a) / n_jobs
        end = a + (i + 1) * (b - a) / n_jobs
        iters = chunk_size + (n_iter % n_jobs if i == n_jobs - 1 else 0)
        chunks.append((f, start, end, iters))
    
    ExecutorClass = ThreadPoolExecutor if executor_type == 'thread' else ProcessPoolExecutor
    
    with ExecutorClass(max_workers=n_jobs) as executor:
        results = executor.map(integrate_chunk_wrap, chunks)
    
    return sum(results)


def compare_executors():
    cpu_count = os.cpu_count() or 4 
    print(f"CPU count: {cpu_count}")
    print(f"integrate(math.cos, 0, math.pi / 2, n_jobs=n_jobs)")
    
    max_jobs = cpu_count * 2
    
    thread_results = []
    process_results = []
    
    print("\nThreadPoolExecutor")
    print(f"{'n_jobs':<10} {'Time (s)':<15} {'Speedup':<10}")
    
    base_time = None
    for n_jobs in range(1, max_jobs + 1):
        start_time = time.time()
        result = integrate(math.cos, 0, math.pi / 2, n_jobs=n_jobs, executor_type='thread')
        elapsed_time = time.time() - start_time
        
        if base_time is None:
            base_time = elapsed_time
            speedup = 1.0
        else:
            speedup = base_time / elapsed_time
        
        thread_results.append((n_jobs, elapsed_time, result, speedup))
        print(f"{n_jobs:<10} {elapsed_time:<15.4f} {speedup:<10.2f}")
    
    print("\nProcessPoolExecutor")
    print(f"{'n_jobs':<10} {'Time (s)':<15} {'Speedup':<10}")
    
    base_time = None
    for n_jobs in range(1, max_jobs + 1):
        start_time = time.time()
        result = integrate(math.cos, 0, math.pi / 2, n_jobs=n_jobs, executor_type='process')
        elapsed_time = time.time() - start_time
        
        if base_time is None:
            base_time = elapsed_time
            speedup = 1.0
        else:
            speedup = base_time / elapsed_time
        
        process_results.append((n_jobs, elapsed_time, result, speedup))
        print(f"{n_jobs:<10} {elapsed_time:<15.4f} {speedup:<10.2f}")
    
    print("\nSummary")
    print(f"{'n_jobs':<10} {'Thread Time (s)':<20} {'Process Time (s)':<20} {'Speedup':<10}")
    
    for i in range(len(thread_results)):
        n_jobs, thread_time, _, _ = thread_results[i]
        _, process_time, _, _ = process_results[i]
        print(f"{n_jobs:<10} {thread_time:<20.4f} {process_time:<20.4f}")
    
if __name__ == "__main__":
    compare_executors()
