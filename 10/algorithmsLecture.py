
class DynArray:
    def __init__(self):
        self.a = 8 * [None]
        self.n = 0
    
    def get(self, i):
        return self.a[i]
    
    def set(self, i, x):
        self.a[i] = [x]
    
    def append(self, x):
        if self.n == len(self.a): # array is full
            self.a = self.a + len(self.a) * [None]
        
        self.a[self.n] = x
        self.n += 1
#
list(map(ord, 'watermelon'))

# Produce a value in the range 0-2^32 - 1

K = 2**32 - 1

def my_hash(s):
    n = 0
    for c in s:
        n = (1_000_003*n + ord(c)) % K
    return n % 64

print(my_hash('aiusdhjwd'))

s = 1_000_003 * "x"
print(s)

print(my_hash(s))


# hash table with a fixed # of buckets
class HashSet:
    def __init__(self, n):
        self.a = [[] for i in range(n)]
    
    # Add x to the hash
    def add(self, s):
        h = my_hash(s) % len(self.a)
        if s not in self.a[h]:
            self.a[h].append(s)
    
    def contains(self, x):
        h = my_hash(s) % len(self.a)
        return s in self.a[h]
    
    
        
        