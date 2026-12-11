
#lru_cache.py - Least Reecently Used (LRU) Cache Implementation


from collections import OrderedDict
from cache_base import Cache


class LRUCache(Cache):
    
    #LRU Cache: The least recently used ..item is removed when cache is full.
    #Uses collections.OrderedDict to track usage order efficiently.
    

    def __init__(self, size: int):
        super().__init__(size)
        self.cache = OrderedDict()  # Maintains access order

    def access(self, item):
        
      #  Access an item. If present → HIT + move to end (most recent).
        #  If not → MISS + insert. removees LRU item if cache is full.
       
        self.access_count += 1

        if item in self.cache:
            self.hits += 1
            self.cache.move_to_end(item)   # Mark as most recently used
        else:
            self.misses += 1
            if len(self.cache) >= self.size:
                self.cache.popitem(last=False)  # Remove least recently used
            self.cache[item] = True

    def get_cache_state(self) -> list:
       #Returns current contents of the cache as a list (LRU → MRU).
        return list(self.cache.keys())

    def reset(self):
        #Resets cache and counters.
        super().reset()
        self.cache = OrderedDict()