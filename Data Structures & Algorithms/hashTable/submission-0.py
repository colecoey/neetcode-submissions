class Pair:
    def __init__(self, key, value):
        self.key = key
        self.val = value
class HashTable:
    
    def __init__(self, capacity: int):
        self.table = [None] * capacity
        self.cap = capacity
        self.size = 0
        self.DELETED = object()

    def hash(self, key):
        index = key % self.cap
        return index

    def insert(self, key: int, value: int) -> None:
        index = self.hash(key)
        first_deleted = None

        for _ in range(self.cap):
            slot = self.table[index]

            if slot is None:
                break

            if slot is self.DELETED:
                if first_deleted is None:
                    first_deleted = index

            elif slot.key == key:
                slot.val = value
                return

            index = (index + 1) % self.cap

        if first_deleted is not None:
            index = first_deleted

        self.table[index] = Pair(key, value)
        self.size += 1
        # If table is half full resize
        if self.size == self.cap // 2:
            self.resize()

    def get(self, key: int) -> int:
        index = self.hash(key)
        for _ in range(self.cap):
            if self.table[index] is None:
                return -1
            if self.table[index] is not self.DELETED and self.table[index].key == key:
                return self.table[index].val
            index += 1
            index = index % self.cap
        return -1

    def remove(self, key: int) -> bool:
        index = self.hash(key)
        for _ in range(self.cap):
            if self.table[index] is None:
                return False
            if self.table[index] is not self.DELETED and self.table[index].key == key:
                self.size -= 1
                self.table[index] = self.DELETED
                return True
            index += 1
            index = index % self.cap
        return False

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.cap

    def resize(self) -> None:
        oldMap = self.table
        self.cap = self.cap * 2
        newMap = [None] * self.cap
        self.size = 0
        self.table = newMap
        for pair in oldMap:
            if pair is not None and pair is not self.DELETED:
                self.insert(pair.key, pair.val)