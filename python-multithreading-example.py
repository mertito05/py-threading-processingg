import threading
import time
import requests
from concurrent.futures import ThreadPoolExecutor
import queue

# Global variables for thread synchronization
print_lock = threading.Lock()
results_queue = queue.Queue()

def download_website(url, thread_id):
    """
    Function to download website content (simulated with delay)
    """
    try:
        # Simulate network delay
        time.sleep(1)
        
        # In a real scenario, you would use:
        # response = requests.get(url)
        # content = response.text
        
        # For demonstration, simulate successful download
        content_length = len(url) * 10  # Simulated content length
        
        # Use lock for thread-safe printing
        with print_lock:
            print(f"Thread {thread_id}: Downloaded {url} "
                  f"(simulated {content_length} bytes)")
        
        # Put result in queue
        results_queue.put((thread_id, url, content_length, "SUCCESS"))
        
    except Exception as e:
        with print_lock:
            print(f"Thread {thread_id}: Failed to download {url} - {e}")
        results_queue.put((thread_id, url, 0, f"ERROR: {e}"))

def worker_thread(urls, thread_id):
    """
    Worker thread that processes multiple URLs
    """
    with print_lock:
        print(f"Thread {thread_id} started, processing {len(urls)} URLs")
    
    for i, url in enumerate(urls):
        download_website(url, thread_id)
        
    with print_lock:
        print(f"Thread {thread_id} completed")

def main():
    print("Python Multithreading Example - threading module")
    print("================================================")
    print()
    
    # List of URLs to "download"
    urls = [
        "https://example.com",
        "https://google.com", 
        "https://github.com",
        "https://stackoverflow.com",
        "https://python.org",
        "https://docker.com",
        "https://kubernetes.io",
        "https://aws.amazon.com"
    ]
    
    # Split URLs among threads
    num_threads = 3
    urls_per_thread = len(urls) // num_threads
    threads = []
    
    print(f"Starting {num_threads} threads to download {len(urls)} URLs")
    print(f"Each thread will handle approximately {urls_per_thread} URLs")
    print()
    
    start_time = time.time()
    
    # Create and start threads
    for i in range(num_threads):
        start_idx = i * urls_per_thread
        end_idx = start_idx + urls_per_thread if i < num_threads - 1 else len(urls)
        thread_urls = urls[start_idx:end_idx]
        
        thread = threading.Thread(
            target=worker_thread,
            args=(thread_urls, i + 1),
            name=f"DownloadThread-{i+1}"
        )
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    
    print()
    print("=" * 50)
    print("DOWNLOAD SUMMARY")
    print("=" * 50)
    
    # Process results from queue
    total_bytes = 0
    successful_downloads = 0
    failed_downloads = 0
    
    while not results_queue.empty():
        thread_id, url, bytes_downloaded, status = results_queue.get()
        if "SUCCESS" in status:
            total_bytes += bytes_downloaded
            successful_downloads += 1
        else:
            failed_downloads += 1
    
    print(f"Total downloads attempted: {successful_downloads + failed_downloads}")
    print(f"Successful downloads: {successful_downloads}")
    print(f"Failed downloads: {failed_downloads}")
    print(f"Total bytes downloaded: {total_bytes}")
    print(f"Total time: {end_time - start_time:.2f} seconds")
    print(f"Average time per download: {(end_time - start_time) / len(urls):.2f} seconds")

def thread_pool_example():
    """
    Alternative example using ThreadPoolExecutor
    """
    print("\n" + "="*60)
    print("ThreadPoolExecutor Example")
    print("="*60)
    
    urls = [
        "https://example.com/page1",
        "https://example.com/page2",
        "https://example.com/page3",
        "https://example.com/page4"
    ]
    
    def download_task(url):
        """Task function for thread pool"""
        time.sleep(0.5)  # Simulate work
        return f"Downloaded {url} (simulated)"
    
    start_time = time.time()
    
    # Using ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(download_task, urls))
    
    end_time = time.time()
    
    print("ThreadPoolExecutor results:")
    for result in results:
        print(f"  {result}")
    print(f"Completed in {end_time - start_time:.2f} seconds")

if __name__ == "__main__":
    main()
    thread_pool_example()
