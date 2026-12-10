
class Queue:
    def __init__(self):
        self.a = []
    
    def add(self, name):
        self.a.append(name)
    
    def peek(self):
        if self.size() == 0:
            return "EMPTY"
        return self.a[0]
    
    def run(self):
        if self.size() == 0:
            return "EMPTY"
        return self.a.pop(0)
    
    def size(self):
        return len(self.a)


n = int(input())
q = Queue()
for i in range(n):
    inp = input().split()
    if inp[0] == 'ADD':
        q.add(inp[1])
    if inp[0] == 'PEEK':
        print(q.peek())
    if inp[0] == 'RUN':
        print(q.run())
    if inp[0] == 'SIZE':
        print(q.size())