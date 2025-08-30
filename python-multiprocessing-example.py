import multiprocessing
import time

def is_prime(n):
    """Check if a number is prime."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def count_primes(start, end, result_dict, process_id):
    """Count primes in the range [start, end] and store in result_dict."""
    print(f"Process {process_id} counting primes from {start} to {end}")
    count = 0
    for num in range(start, end + 1):
        if is_prime(num):
            count += 1
    result_dict[process_id] = count
    print(f"Process {process_id} found {count} primes")

def main():
    print("Python Multiprocessing Example - multiprocessing module")
    print("=======================================================")
    print()

    start_time = time.time()

    manager = multiprocessing.Manager()
    result_dict = manager.dict()

    # Define ranges for processes
    ranges = [
        (1, 25000),
        (25001, 50000),
        (50001, 75000),
        (75001, 100000)
    ]

    processes = []
    for i, (start, end) in enumerate(ranges):
        p = multiprocessing.Process(target=count_primes, args=(start, end, result_dict, i+1))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    total_primes = sum(result_dict.values())
    end_time = time.time()

    print()
    print(f"Total primes found: {total_primes}")
    print(f"Total time taken: {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()
