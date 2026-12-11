from collections import defaultdict
from cache_base import Cache


class LFUCache(Cache):
    
    # LFU Cache: The least frequently used item is evicted when cache is full.
    # Tracks how many times each item has been accessed.
    # Ties in frequency are broken by evicting the oldest among them (FIFO tie-break).
    

    def __init__(self, size: int):
        super().__init__(size)
        self.cache = {}                 
        self.freq_map = defaultdict(list)  # frequency  map with [items in insertion order]
        self.min_freq = 0
        self.item_freq = {}              # map item to  its current frequency

    def access(self, item):
        
        # Access an item. If present → HIT + increment frequency.
        # If not → MISS + insert at frequency 1. Evicts LFU item if full.
        
        self.access_count += 1

        if item in self.item_freq:
            self.hits += 1
            self._increment_freq(item)
        else:
            self.misses += 1
            if len(self.item_freq) >= self.size:
                self._evict()
            self._insert(item)

    def _insert(self, item):
        # """Insert a new item with frequency 1.
        self.item_freq[item] = 1
        self.freq_map[1].append(item)
        self.min_freq = 1

    def _increment_freq(self, item):
        # Increment the frequency of an existing item.
        freq = self.item_freq[item]
        self.item_freq[item] = freq + 1
        self.freq_map[freq].remove(item)
        if not self.freq_map[freq] and freq == self.min_freq:
            self.min_freq += 1
        self.freq_map[freq + 1].append(item)

    def _evict(self):
        #Evict the least frequently used item (oldest if tie).
        if self.freq_map[self.min_freq]:
            evicted = self.freq_map[self.min_freq].pop(0)
            del self.item_freq[evicted]

    def get_cache_state(self) -> list:
        #Returns current items in cache with their frequencies.
        return [(item, freq) for item, freq in self.item_freq.items()]

    def reset(self):
       #Resets cache and counters.
        super().reset()
        self.cache = {}
        self.freq_map = defaultdict(list)
        self.min_freq = 0
        self.item_freq = {}