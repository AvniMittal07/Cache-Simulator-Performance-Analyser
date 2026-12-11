#cache_base.py - Abstract Base Class for Cache Simulators

class Cache:
    
    def __init__(self, size: int):
        if size <= 0:
            raise ValueError("Cache size must be a positive integer.")
        self.size = size
        self.hits = 0
        self.misses = 0
        self.access_count = 0

    def access(self, item):
        # Access an item in the cache. Must be implemented by subclasses.
        raise NotImplementedError("Subclasses must implement the access() method.")

    def reset(self):
        #Reset hit/miss counters and clear cache.
        self.hits = 0
        self.misses = 0
        self.access_count = 0

    def hit_ratio(self) -> float:
        #Returns the hit ratio as a float between 0 and 1.
        return self.hits / self.access_count if self.access_count > 0 else 0.0

    def miss_ratio(self) -> float:
        #Returns the miss ratio as a float between 0 and 1.
        return self.misses / self.access_count if self.access_count > 0 else 0.0

    def stats(self) -> dict:
        #Returns a dictionary of performance statistics.
        return {
            "hits": self.hits,
            "misses": self.misses,
            "total_accesses": self.access_count,
            "hit_ratio": round(self.hit_ratio(), 4),
            "miss_ratio": round(self.miss_ratio(), 4),
        }

    def __repr__(self):
        return f"{self.__class__.__name__}(size={self.size}, hits={self.hits}, misses={self.misses})"