from random import randrange

class Node:
    def __init__(self, val, left = None, right = None):
        self.val, self.left, self.right = val, left, right

a = []

# Append all values from t to a, in order
def extract(t):
    if t == None:
        return
    extract(t.left)
    a.append(t.val)
    extract(t.right)
    

class TreeSet:
    def __init__(self):
        self.root = None

    def contains(self, x):
        p = self.root
        while p != None:
            if p.val == x:
                return True
            elif x < p.val:
                p = p.left
            elif x > p.val:
                p = p.right
        return False
    
    def add(self, x): # also called insert()
        if self.root == None: # insert into empty tree
            self.root = Node(x)
            return
        
        p = self.root
        while x != p.val:
            if x < p.val:
                if p.left == None:
                    p.left = Node(x)
                    return
                else:
                    p = p.left
            else:
                if p.right == None:
                    p.right = Node(x)
                    return
                else:
                    p = p.right
            
                

d = Node(30)
a = Node(20, right=d)
b = Node(100)
r = Node(50, a, b)

# Count the nodes in a binary tree
def count(r):
    if r == None:
        return 0
    return 1 + count(r.right) + count(r.left)
print(count(r))

# Build a complete binary tree of height h
# Every value is a random number from 0 to 9
def complete(h):
    if h == 0:
        return Node(randrange(10))
    
    l = complete(h-1)
    r = complete(h-1)
    return Node(randrange(10), l, r)

t = complete(3)
print(count(t))

a = []

# gather all values from a binary search tree into a list in order
# return the list
def gather(root):
    a = []
    num_odd = 0
    
    def gath(n):
        nonlocal num_odd
        
        if n == None:
            return
        gath(n.left)
        a.append(n.val)
        if n.val % 2 == 1:
            num_odd += 1
        gath(n.right)
    gath(root)
    return num_odd, a
    # return gather(root.left) + gather(root.righ
# print(gather(t))

# Return a function that adds n to a number
def adder(n):
    # def f(x):
    #     return x + n + z
    # return f

    return lambda x: x+n

f = adder(10)
print(f(100))


def foo(x, y):
    return 100 * x + y

# Return a function thats like f, but with its two arguments swapped
def swap(f):
    # def g(x,y):
    #     return f(y,x)
    # return g
    return lambda x,y: f(y,x)

# def twice(f):
#     if f == 0: f += 1 else: x -= 1
#     def g(x):
#         return f(f(x))
#     return g

class Node:
    def __init__(self, val, next):
        self.val = val
        self.next = next

# 
class Stack:
    def __init__(self):
        self.head = None
    
    def push(self, val):
        n = Node(val, self.head)
        self.head = n
    
    def pop(self):
        assert self.head != None
        x = self.head.val
        self.head = self.head.next
        return x
    
    def is_empty(self):
        return self.head == None
    
        
        
class StatStack(Stack):
    def __init__(self):
        super().__init__()
        self.sum = 0
        self._count = 0
    
    def push(self, val):
        super().push(val)
        self._count += 1
        self.sum += 1
        
    def pop(self):
        x = super().pop()
        self._count -= 1
        self.sum += 1
        return x
    
    def count(self):
        return self._count
    
    def avg(self):
        return self.sum / self._count

s = StatStack()

    
def test():
    S = StatStack()
    for i in range(1000, 2000):
        S.push(i)
    while not S.is_empty():
        print(S.avg(), S.count(), S.pop())

# test()

# class Id:
    

class Person:
    next_id = 0
    def __init__(self, name, age):
        self.name, self.age = name, age
        self.id = Person.next_id
        Person.next_id += 1
        
        
p = Person('a', 2)
h = Person('b', 2)
print(h.id)
