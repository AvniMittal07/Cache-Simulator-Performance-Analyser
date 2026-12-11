
#mru_cache.py - Most Recently Used (MRU) Cache Implementation

from collections import OrderedDict
from cache_base import Cache


class MRUCache(Cache):
    
    # MRU Cache: The most recently used item is evicted when cache is full.
    # Opposite of LRU — useful when recent items are less likely to be reused.
    # Uses collections.OrderedDict to track usage order efficiently.
    
    def __init__(self, size: int):
        super().__init__(size)
        self.cache = OrderedDict()  # Maintains access order

    def access(self, item):
       
        # Access an item. If present → HIT + move to end (mark as most recent).
        # If not → MISS + insert. Evicts/removes MRU item (last item) if cache is full.
        
        self.access_count += 1

        if item in self.cache: 
            self.hits += 1
            self.cache.move_to_end(item)   # Mark as most recently used
        else:
            self.misses += 1
            if len(self.cache) >= self.size:
                self.cache.popitem(last=True)  # Remove most recently used
            self.cache[item] = True

    def get_cache_state(self) -> list:
        #Returns current contents of the cache as a list (oldest → newest).
        return list(self.cache.keys())

    def reset(self):
        #Resets cache and counters.
        super().reset()
        self.cache = OrderedDict()