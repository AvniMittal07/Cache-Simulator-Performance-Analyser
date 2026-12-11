
#main.py — Cache Simulator Entry Point


import sys
from collections import defaultdict

from fifo_cache import FIFOCache
from lru_cache  import LRUCache
from lfu_cache  import LFUCache
from mru_cache  import MRUCache
from direct_mapped_cache import DirectMappedCache

# Your files
from utils import (
    timer,
    generate_cyclic_sequence,
    generate_repeated_pattern,
    analyze_sequence,
    build_summary,
    print_summary,
    hit_ratio,
)

from visualizer import (
    build_dataframe,
    print_dataframe_summary,
    plot_hit_ratio,
    plot_hits_misses,
    plot_heatmap,
    plot_best_algo_pie,
    plot_dashboard,
)



ALGORITHMS = {
    "FIFO": FIFOCache,
    "LRU" : LRUCache,
    "LFU" : LFUCache,
    "MRU" : MRUCache,
    "Direct": DirectMappedCache,
}



def get_cache_size():
    while True:
        try:
            size = int(input("Enter cache size (e.g. 3): ").strip())
            if size <= 0:
                raise ValueError("Cache size must be a positive integer.")
            return size
        except ValueError as e:
            print(f"[ERROR] Invalid input — {e}. Please try again.")


def get_sequence_choice():
    print("\nChoose access sequence:")
    print("  1. Default demo sequence")
    print("  2. Cyclic sequence (e.g. ABCABC...)")
    print("  3. Repeated pattern")
    print("  4. Custom sequence (enter manually)")

    while True:
        try:
            choice = int(input("Enter choice (1-4): ").strip())
            if choice not in [1, 2, 3, 4]:
                raise ValueError("Choice must be between 1 and 4.")
            return choice
        except ValueError as e:
            print(f"[ERROR] {e}. Try again.")


def get_sequence(choice):
    if choice == 1:
        return list("ABABCDCDABABCDAB")

    elif choice == 2:
        elements = input("Enter elements (e.g. A B C): ").strip().split()
        try:
            length = int(input("How many total accesses? "))
        except ValueError:
            print("[WARN] Invalid length. Using 15.")
            length = 15
        return generate_cyclic_sequence(elements, length)

    elif choice == 3:
        pattern = input("Enter pattern (e.g. A B C): ").strip().split()
        try:
            times = int(input("Repeat how many times? "))
        except ValueError:
            print("[WARN] Invalid repeat count. Using 3.")
            times = 3
        return generate_repeated_pattern(pattern, times)

    elif choice == 4:
        raw = input("Enter sequence items separated by spaces: ").strip().split()
        if not raw:
            raise ValueError("Sequence cannot be empty.")
        return raw

    else:
        raise ValueError("Invalid sequence choice.")



@timer
def run_simulation(sequence, cache_size):

    # Runs all 4 cache algorithms on the given sequence and cache size.
    # Uses cache.reset() between runs (from cache_base).
    # Returns dict: {algo_name: cache_object}

    cache_objects = {}

    for name, CacheClass in ALGORITHMS.items():
        cache = CacheClass(cache_size)
        for item in sequence:
            cache.access(item)

        stats = cache.stats()   # uses stats() method from cache_base.py
        print(f"  [{name}]  Hits: {stats['hits']}  |  Misses: {stats['misses']}  |  Hit Ratio: {stats['hit_ratio']*100:.1f}%")
        cache_objects[name] = cache

    return cache_objects



@timer
def run_size_sweep(sequence, sizes):
    
    # Runs simulation across multiple cache sizes.
    # Returns results_dict: {"FIFO": [(hits, misses), ...], ...}
    # Uses cache.reset() so same object can be reused cleanly.
    
    results_dict = defaultdict(list)

    for size in sizes:
        for name, CacheClass in ALGORITHMS.items():
            cache = CacheClass(size)
            for item in sequence:
                cache.access(item)
            stats = cache.stats()   # from cache_base.py
            results_dict[name].append((stats["hits"], stats["misses"]))

    return dict(results_dict)



# Prints results
def print_all_summaries(cache_objects):
    print("\n" + "="*50)
    print("         SIMULATION RESULTS SUMMARY")
    print("="*50)
    for algo, cache in cache_objects.items():
        summary = build_summary(cache, algo)   # uses cache.stats() internally
        print_summary(summary)



# main

def main():
    print("=" * 55)
    print("     CACHE REPLACEMENT ALGORITHM SIMULATOR")
    print("     Algorithms: FIFO | LRU | LFU | MRU")
    print("=" * 55)

    # Step 1: Get cache size
    cache_size = get_cache_size()

    # Step 2: Get access sequence
    choice = get_sequence_choice()
    try:
        sequence = get_sequence(choice)
    except ValueError as e:
        print(f"[ERROR] {e}")
        sys.exit(1)

    if not sequence:
        print("[ERROR] Sequence is empty. Exiting.")
        sys.exit(1)

    print(f"\n[INFO] Sequence ({len(sequence)} accesses): {sequence}")

    # Step 3: Analyze sequence
    analyze_sequence(sequence)

    # Step 4: Run simulation for fixed cache size
    print(f"\n[SIM] Running simulation for cache size = {cache_size}...\n")
    cache_objects = run_simulation(sequence, cache_size)
    print_all_summaries(cache_objects)

    # Step 5: Sweep across multiple sizes
    sizes = list(range(1, min(len(set(sequence)), 8) + 1))
    print(f"\n[SWEEP] Comparing across cache sizes: {sizes}\n")
    results_dict = run_size_sweep(sequence, sizes)

    # Step 6: Build pandas DataFrame
    from visualizer import build_dataframe, print_dataframe_summary
    df = build_dataframe(sizes, results_dict)
    print_dataframe_summary(df)

    # Step 7: Visualizations
    print("\n[VIZ] Generating visualizations...\n")
    fixed = min(cache_size, max(sizes))

    # print("Opening Plot 1: Hit Ratio vs Cache Size...")
    # plot_hit_ratio(df)

    # print("Opening Plot 2: Hits vs Misses bar chart...")
    # plot_hits_misses(df, fixed_size=fixed)

    # print("Opening Plot 3: Heatmap...")
    # plot_heatmap(df)

    # print("Opening Plot 4: Best algorithm pie chart...")
    # plot_best_algo_pie(df)


    print("Opening Dashboard (all plots)...")
    plot_dashboard(df, fixed_size=fixed, save_path="cache_dashboard.png")

    print("\n[DONE] Simulation complete!")


if __name__ == "__main__":
    main()
