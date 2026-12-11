# fifo_cache.py - First In First Out (FIFO) Cache Implementation

from collections import deque
from cache_base import Cache


class FIFOCache(Cache):
   
    # FIFO Cache: The oldest item is removed when cache is full.
    # it Uses collections.deque for efficient append/popleft operations.
    

    def __init__(self, size: int):
        super().__init__(size)
        self.cache = deque()   # queue helps to maintain elements in order 

    def access(self, item):
        # Access an item. If present → HIT. If not → MISS + insert.
        # remove the oldest item if cache is full.

        self.access_count += 1

        if item in self.cache:
            self.hits += 1
        else:
            self.misses += 1
            if len(self.cache) >= self.size:
                evicted = self.cache.popleft()  # Remove oldest
            self.cache.append(item)             # Insert newest

    def get_cache_state(self) -> list:
        #Returns current contents of the cache as a list.
        return list(self.cache)

    def reset(self):
       #Resets cache and counters.
        super().reset()
        self.cache = deque()