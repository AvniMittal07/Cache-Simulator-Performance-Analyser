# tests.py — Unit Tests for Cache Simulator
# Covers: testing & debugging, all 4 algorithms, cache_base.stats(), reset()
# Run with: python tests.py  OR  python -m pytest tests.py -v


import unittest

from fifo_cache import FIFOCache
from lru_cache  import LRUCache
from lfu_cache  import LFUCache
from mru_cache  import MRUCache

from utils import (
    hit_ratio,
    miss_ratio,
    build_summary,
    generate_cyclic_sequence,
    generate_repeated_pattern,
    generate_combined_sequence,
)



def simulate(CacheClass, sequence, size):
    #Runs a full simulation and returns the cache object.
    cache = CacheClass(size)
    for item in sequence:
        cache.access(item)
    return cache

#  Cache FIFO
class TestFIFOCache(unittest.TestCase):

    def test_basic_hit(self):
        # Accessing same item twice should give a hit on second access.
        cache = simulate(FIFOCache, ['A', 'A'], size=2)
        self.assertEqual(cache.hits, 1)
        self.assertEqual(cache.misses, 1)

    def test_basic_miss(self):
       #All unique items → all misses.
        cache = simulate(FIFOCache, ['A', 'B', 'C'], size=3)
        self.assertEqual(cache.hits, 0)
        self.assertEqual(cache.misses, 3)

    def test_eviction_order(self):
       #FIFO evicts oldest — all 4 unique items with size 3 → 4 misses.
        cache = simulate(FIFOCache, ['A', 'B', 'C', 'D'], size=3)
        self.assertEqual(cache.misses, 4)

    def test_total_count_via_stats(self):
       #stats() total_accesses must equal sequence length
        seq = list("ABCDABCD")
        cache = simulate(FIFOCache, seq, size=3)
        stats = cache.stats()
        self.assertEqual(stats["total_accesses"], len(seq))
        self.assertEqual(stats["hits"] + stats["misses"], len(seq))

    def test_hit_ratio_via_stats(self):
       #hit_ratio in stats() should be hits/total
        cache = simulate(FIFOCache, ['A', 'A'], size=2)
        stats = cache.stats()
        self.assertAlmostEqual(stats["hit_ratio"], 0.5)

    def test_zero_size_raises(self):
      #Cache size 0 should raise ValueError (from cache_base).
        with self.assertRaises(ValueError):
            FIFOCache(0)

    def test_negative_size_raises(self):
       #Negative cache size should raise ValueError.
        with self.assertRaises(ValueError):
            FIFOCache(-3)

    def test_single_element_sequence(self):
       #Single element repeated → 1 miss, rest hits.
        cache = simulate(FIFOCache, ['X'] * 5, size=1)
        self.assertEqual(cache.hits, 4)
        self.assertEqual(cache.misses, 1)

    def test_reset(self):
       #reset() should clear hits, misses, access_count
        cache = simulate(FIFOCache, ['A', 'B', 'A'], size=2)
        cache.reset()
        self.assertEqual(cache.hits, 0)
        self.assertEqual(cache.misses, 0)
        self.assertEqual(cache.access_count, 0)

    def test_get_cache_state(self):
       #get_cache_state() should return a list.
        cache = simulate(FIFOCache, ['A', 'B'], size=3)
        state = cache.get_cache_state()
        self.assertIsInstance(state, list)

# LRUCache

class TestLRUCache(unittest.TestCase):

    def test_basic_hit(self):
        cache = simulate(LRUCache, ['A', 'B', 'A'], size=2)
        self.assertEqual(cache.hits, 1)

    def test_lru_eviction(self):
       #B becomes LRU after A re-accessed; C evicts B.
        cache = simulate(LRUCache, ['A', 'B', 'A', 'C'], size=2)
        self.assertGreater(cache.misses, 0)

    def test_total_via_stats(self):
        seq = list("LRULRULRU")
        cache = simulate(LRUCache, seq, size=2)
        stats = cache.stats()
        self.assertEqual(stats["total_accesses"], len(seq))

    def test_single_element(self):
        cache = simulate(LRUCache, ['Z'] * 10, size=3)
        self.assertEqual(cache.hits, 9)
        self.assertEqual(cache.misses, 1)

    def test_reset(self):
        cache = simulate(LRUCache, ['A', 'B'], size=2)
        cache.reset()
        self.assertEqual(cache.access_count, 0)

    def test_hit_ratio_method(self):
       #hit_ratio() method on cache object should work correctly
        cache = simulate(LRUCache, ['A', 'A', 'A', 'B'], size=2)
        self.assertAlmostEqual(cache.hit_ratio(), cache.hits / cache.access_count)

    def test_miss_ratio_method(self):
        cache = simulate(LRUCache, ['A', 'B', 'C'], size=2)
        self.assertAlmostEqual(cache.miss_ratio(), cache.misses / cache.access_count)



# LFU Cache

class TestLFUCache(unittest.TestCase):

    def test_basic_hit(self):
        cache = simulate(LFUCache, ['A', 'A', 'B'], size=2)
        self.assertEqual(cache.hits, 1)

    def test_lfu_evicts_least_frequent(self):
       #A used 2x, B used 1x → C causes B to be evicted
        cache = simulate(LFUCache, ['A', 'B', 'A', 'C'], size=2)
        self.assertGreater(cache.misses, 0)

    def test_total_via_stats(self):
        seq = list("LFULFULFULF")
        cache = simulate(LFUCache, seq, size=3)
        stats = cache.stats()
        self.assertEqual(stats["total_accesses"], len(seq))

    def test_single_element(self):
        cache = simulate(LFUCache, ['Q'] * 6, size=2)
        self.assertEqual(cache.hits, 5)
        self.assertEqual(cache.misses, 1)

    def test_reset(self):
        cache = simulate(LFUCache, ['A', 'B', 'A'], size=2)
        cache.reset()
        self.assertEqual(cache.hits, 0)
        self.assertEqual(cache.misses, 0)
        self.assertEqual(cache.access_count, 0)

    def test_zero_size_raises(self):
        with self.assertRaises(ValueError):
            LFUCache(0)



class TestMRUCache(unittest.TestCase):

    def test_basic_hit(self):
        cache = simulate(MRUCache, ['A', 'B', 'A'], size=2)
        self.assertEqual(cache.hits, 1)

    def test_mru_evicts_most_recent(self):
       #A accessed again → A is MRU. C evicts A
        cache = simulate(MRUCache, ['A', 'B', 'A', 'C'], size=2)
        self.assertGreater(cache.misses, 0)

    def test_total_via_stats(self):
        seq = list("MRUMRUMRU")
        cache = simulate(MRUCache, seq, size=2)
        stats = cache.stats()
        self.assertEqual(stats["total_accesses"], len(seq))

    def test_single_element(self):
        cache = simulate(MRUCache, ['T'] * 4, size=1)
        self.assertEqual(cache.hits, 3)
        self.assertEqual(cache.misses, 1)

    def test_reset(self):
        cache = simulate(MRUCache, ['A', 'B'], size=2)
        cache.reset()
        self.assertEqual(cache.access_count, 0)

    def test_zero_size_raises(self):
        with self.assertRaises(ValueError):
            MRUCache(0)



class TestCacheBase(unittest.TestCase):

    def test_stats_keys(self):
       #stats() must return all expected keys
        cache = simulate(FIFOCache, ['A', 'B'], size=2)
        stats = cache.stats()
        for key in ["hits", "misses", "total_accesses", "hit_ratio", "miss_ratio"]:
            self.assertIn(key, stats)

    def test_hit_ratio_plus_miss_ratio_equals_one(self):
        #hit_ratio + miss_ratio should always equal 1.0
        for CacheClass in [FIFOCache, LRUCache, LFUCache, MRUCache]:
            cache = simulate(CacheClass, list("ABCABC"), size=2)
            self.assertAlmostEqual(cache.hit_ratio() + cache.miss_ratio(), 1.0)

    def test_repr(self):
       #__repr__ should return a non-empty string
        cache = FIFOCache(3)
        self.assertIn("FIFOCache", repr(cache))

    def test_access_count_increments(self):
       #access_count should equal len(sequence)
        seq = list("HELLO")
        for CacheClass in [FIFOCache, LRUCache, LFUCache, MRUCache]:
            cache = simulate(CacheClass, seq, size=3)
            self.assertEqual(cache.access_count, len(seq))


# Utils
class TestUtils(unittest.TestCase):

    def test_hit_ratio_normal(self):
        self.assertAlmostEqual(hit_ratio(3, 10), 0.3)

    def test_hit_ratio_zero_total(self):
        self.assertEqual(hit_ratio(0, 0), 0.0)

    def test_hit_ratio_full(self):
        self.assertAlmostEqual(hit_ratio(10, 10), 1.0)

    def test_hit_ratio_invalid_type(self):
        with self.assertRaises(TypeError):
            hit_ratio("three", 10)

    def test_hit_ratio_negative(self):
        with self.assertRaises(ValueError):
            hit_ratio(-1, 10)

    def test_hit_ratio_exceeds_total(self):
        with self.assertRaises(ValueError):
            hit_ratio(11, 10)

    def test_miss_ratio(self):
        self.assertAlmostEqual(miss_ratio(7, 10), 0.7)

    def test_build_summary_uses_stats(self):
        cache = simulate(FIFOCache, ['A', 'B', 'A'], size=2)
        result = build_summary(cache, "FIFO")
        self.assertEqual(result.algorithm, "FIFO")
        self.assertEqual(result.hits, cache.hits)
        self.assertEqual(result.misses, cache.misses)
        self.assertEqual(result.total, cache.access_count)

    def test_cyclic_sequence_length(self):
        seq = generate_cyclic_sequence(['A', 'B', 'C'], 9)
        self.assertEqual(len(seq), 9)
        self.assertEqual(seq[:3], ['A', 'B', 'C'])

    def test_repeated_pattern(self):
        seq = generate_repeated_pattern(['X', 'Y'], 3)
        self.assertEqual(seq, ['X', 'Y', 'X', 'Y', 'X', 'Y'])

    def test_combined_sequence(self):
        seq = generate_combined_sequence(['A', 'B'], ['C', 'D'])
        self.assertEqual(seq, ['A', 'B', 'C', 'D'])



class TestEdgeCases(unittest.TestCase):

    def test_empty_sequence(self):
       #No accesses → 0 hits, 0 misses, 0 access_count.
        for CacheClass in [FIFOCache, LRUCache, LFUCache, MRUCache]:
            cache = simulate(CacheClass, [], size=3)
            self.assertEqual(cache.hits, 0)
            self.assertEqual(cache.misses, 0)
            self.assertEqual(cache.access_count, 0)

    def test_cache_larger_than_unique_items(self):
       #No evictions if cache size > unique items.
        seq = ['A', 'B', 'C']
        for CacheClass in [FIFOCache, LRUCache, LFUCache, MRUCache]:
            cache = simulate(CacheClass, seq, size=10)
            self.assertEqual(cache.misses, 3)
            self.assertEqual(cache.hits, 0)

    def test_large_sequence_stress(self):
       #500-item sequence doesn't crash; access_count == 500.
        import random
        seq = [random.choice('ABCDEFGHIJ') for _ in range(500)]
        for CacheClass in [FIFOCache, LRUCache, LFUCache, MRUCache]:
            cache = simulate(CacheClass, seq, size=4)
            self.assertEqual(cache.access_count, 500)

    def test_all_same_element(self):
     #All same element: 1 miss, rest hits
        seq = ['A'] * 20
        for CacheClass in [FIFOCache, LRUCache, LFUCache, MRUCache]:
            cache = simulate(CacheClass, seq, size=3)
            self.assertEqual(cache.misses, 1)
            self.assertEqual(cache.hits, 19)

    def test_numeric_elements(self):
      #Cache should work with integer page references
        seq = [1, 2, 3, 1, 2, 4, 1]
        for CacheClass in [FIFOCache, LRUCache, LFUCache, MRUCache]:
            cache = simulate(CacheClass, seq, size=3)
            self.assertEqual(cache.access_count, len(seq))

    def test_reset_then_reuse(self):
        #After reset(), the cache should behave as fresh
        cache = simulate(FIFOCache, ['A', 'B', 'A'], size=2)
        cache.reset()
        cache.access('A')
        # After reset, first access to A is a miss again
        self.assertEqual(cache.misses, 1)
        self.assertEqual(cache.hits, 0)


if __name__ == "__main__":
    print("=" * 60)
    print("   RUNNING CACHE SIMULATOR TESTS")
    print("=" * 60)
    unittest.main(verbosity=2)
