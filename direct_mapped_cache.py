# direct_mapped_cache.py - Direct-Mapped Cache Implementation

from cache_base import Cache

class DirectMappedCache(Cache):

    # Direct-Mapped Cache: Each item maps to exactly one specific slot.
    # Formula: index = item % cache_size
    # If a different item maps to the same index, the existing one is evicted.
 

    def __init__(self, size: int):
        super().__init__(size)
        # Initialize cache with None for all slots
        self.cache = [None] * size

    def access(self, item):

        # Access an item. 
        # Calculates index. If item is at that index -> HIT.
        # Otherwise -> MISS + Replace whatever is at that index.
        # Ensure the item is an integer for mapping; 
        # if using strings, you could use hash(item) % self.size

        try:
            index = int(item) % self.size
        except ValueError:
            index = hash(item) % self.size

        self.access_count += 1

        if self.cache[index] == item:
            self.hits += 1
        else:
            self.misses += 1
            # Eviction is implicit: we just overwrite the slot
            self.cache[index] = item

    def get_cache_state(self) -> list:
      #Returns current contents of the cache slots
        return self.cache

    def reset(self):
       #Resets cache and counters
        super().reset()
        self.cache = [None] * self.size