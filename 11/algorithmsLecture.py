# print(hash('pizza'))

class HashSet:
    def __init__(self, buckets):
        self.a = [[] for i in range(buckets)]
    
    def add(self, x):
        h = hash(x) % len(self.a)
        if x not in self.a[h]:
            self.a[h].append(x)
    
    def contains(self, x):
        h = hash(x) % len(self.a)
        return x in self.a[h]

    def remove(self, x):
        h = hash(x) % len(self.a)
        if x in self.a[h]:
            self.a[h].remove(x)
    
# print(hash((2,4, 6)))
# a = [2,4,6]


def parent(i):
    return (i - 1) // 2

class Heap:
    def __init__(self):
        self.a = []
    
    def add(self, x):
        self.a.append(x)
        # Up heap operation
        i = len(self.a) - 1
        while i > 0 and self.a[i] < self.a[parent(i)]:
            self.a[i], self.a[parent(i)] = self.a[parent(i)], self.a[i]
            i = parent(i)
    
    def remove_smallest(self):
        # TODO - implement this 
        pass

