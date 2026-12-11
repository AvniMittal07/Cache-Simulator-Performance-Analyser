
# utils.py — Utility functions for Cache Simulator


import time
import functools
import itertools
from collections import namedtuple, Counter



# decorator: timer — it measures execution time
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"[TIMER] '{func.__name__}' ran in {end - start:.6f} seconds")
        return result
    return wrapper



def logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling '{func.__name__}' with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] '{func.__name__}' returned: {result}")
        return result
    return wrapper


# Validate inputs (here we have used exception handling inside decorator)
def validate_positive(func):
    @functools.wraps(func)
    def wrapper(hits, total, *args, **kwargs):
        if not isinstance(hits, (int, float)) or not isinstance(total, (int, float)):
            raise TypeError("hits and total must be numeric values.")
        if hits < 0 or total < 0:
            raise ValueError("hits and total must be non-negative.")
        if hits > total:
            raise ValueError("hits cannot exceed total accesses.")
        return func(hits, total, *args, **kwargs)
    return wrapper



CacheResult = namedtuple("CacheResult", ["algorithm", "cache_size", "hits", "misses", "total", "hit_ratio"])



@validate_positive
def hit_ratio(hits, total):
  #Returns hit ratio
    return round(hits / total, 4) if total > 0 else 0.0


def miss_ratio(misses, total):
 #Returns miss ratio
    return round(misses / total, 4) if total > 0 else 0.0



# sequence generator
def generate_cyclic_sequence(elements, repeat):
 
    # e.g. elements=['A','B','C'], repeat=9 → ['A','B','C','A','B','C','A','B','C']

    return list(itertools.islice(itertools.cycle(elements), repeat))


def generate_combined_sequence(*sequences):
#Chains multiple sequences into one
    return list(itertools.chain(*sequences))


def generate_repeated_pattern(pattern, times):
    # e.g. pattern=['A','B'], times=3 → ['A','B','A','B','A','B']
    return list(itertools.chain.from_iterable(itertools.repeat(pattern, times)))


def generate_product_sequence(elements, length=2):
  #Generates all combinations of elements of given length
    return [list(p) for p in itertools.product(elements, repeat=length)]



# frequency analysis
def analyze_sequence(sequence):
    """Returns a frequency analysis of access patterns using collections.Counter."""
    freq  = Counter(sequence)
    total = len(sequence)
    print("\n[SEQUENCE ANALYSIS]")
    print(f"  Total accesses : {total}")
    print(f"  Unique elements: {len(freq)}")
    print(f"  Top 5 accessed : {freq.most_common(5)}")
    return freq


def build_summary(cache_obj, algorithm_name):

#    Builds a CacheResult namedtuple from a cache object.
 #   Uses the cache object's own stats() method (from cache_base.py).
  
    stats = cache_obj.stats()   # dict: hits, misses, total_accesses, hit_ratio, miss_ratio
    return CacheResult(
        algorithm  = algorithm_name,
        cache_size = cache_obj.size,
        hits       = stats["hits"],
        misses     = stats["misses"],
        total      = stats["total_accesses"],
        hit_ratio  = stats["hit_ratio"]
    )


def print_summary(result: CacheResult):
    # Pretty prints a CacheResult namedtuple.
    print(f"\n{'='*40}")
    print(f"  Algorithm  : {result.algorithm}")
    print(f"  Cache Size : {result.cache_size}")
    print(f"  Total      : {result.total}")
    print(f"  Hits       : {result.hits}")
    print(f"  Misses     : {result.misses}")
    print(f"  Hit Ratio  : {result.hit_ratio * 100:.2f}%")
    print(f"{'='*40}")
