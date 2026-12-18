from collections import OrderedDict

class LRUCache:
    lru_cache: OrderedDict

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lru_cache = OrderedDict(maxlen=capacity)

    def get(self, key: int) -> int:
        try:
            value = self.lru_cache[key]
            self.lru_cache.move_to_end(key, last=False)
            return value
        except:
            return -1

    def put(self, key: int, value: int) -> None:
        self.lru_cache[key] = value
        self.lru_cache.move_to_end(key, last=False)
        if len(self.lru_cache) > self.capacity:
            self.lru_cache.popitem(last=True)

