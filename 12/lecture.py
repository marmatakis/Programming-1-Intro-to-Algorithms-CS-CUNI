

# def dfs(g, start):
#     visited = [False] * len(g)
    
#     def visit(v):
#         print('visiting', v)
#         visited[v] = True
#         for w in g[v]:
#             if not visited[v]:
#                 visit(w)
#     visit(start)


def read_graph(file):
    g = {}
    
    def add(v, w):
        if v not in g:
            g[v] = []
        g[v].append(w)
    
    with open(file) as f:
        for line in f:
            source, dest = line.split(":")
            for c in dest.split():
                add(source, c)
                add(c, source)
    return g

def dfs(g, start):
    visited = set()
    
    def visit(v, depth):
        print(' '*depth, v)
        visited.add(v)
        for w in g[v]:
            if w not in visited:
                visit(w, depth+1)
    visit(start, 0)

europe = read_graph('12/europe.txt')

# dfs(europe, 'ireland')

from collections import deque, defaultdict

def bfs_path(g, start, goal):
    visited = {start}
    pred = {}
    pred[start] = None
    
    q = deque()
    q.append(start)
    
    while len(q) > 0:
        v = q.popleft()
        if v == goal:
            path = []
            while True:
                path.append(v)
                if pred[v] == None:
                    break
                v = pred[v]
            path.reverse()
            return path
        for w in g[v]:
            if w not in visited:
                q.append(w)
                visited.add(w)
                pred[w] = v
    return None

def search(g, start):
    visited = {start}
    q = []
    q.append(start)
    
    while len(q) > 0:
        v = q.pop()
        print('visiting', v)
        
        for w in g[v]:
            if w in visited:
                continue
            q.append(w)
            visited.add(w)
# print(search(europe, 'ireland'))
# print(bfs_path(europe, 'ireland', 'greece'))



knight_dirs = [(2, -1), (2, 1), (-2, 1), (-2, -1),
               (1, 2), (1, -2), (-1, 2), (-1, -2)]

def next(state):
    x, y = state
    return [(x + dx, y + dy) for dx, dy in knight_dirs
            if 0 <= x + dx <= 7 and 0 <= y + dy <= 7]


def knight_path(start, goal):
    prev = {start: None}
    q = deque()
    q.append(start)
    
    while len(q) > 0:
        state = q.popleft()
        if state == goal:
            path = []
            while state != None:
                path.append(state)
                state = prev[state]
            path.reverse()
            return path
        
        for n in next(state):
            if n not in prev:
                prev[n] = state
                q.append(n)
                
# print(knight_path((0, 0), (6, 7)))

def find_zero(p):
    for x in range(3):
        for y in range(3):
            if p[x][y] == 0:
                return x,y
    assert False

dirs = [(1,0), (-1, 0), (0, -1), (0,1)]

def neighbors(p):
    n = []
    zx, zy = find_zero(p)
    
    for dx, dy in dirs:
        x1, y1 = zx + dx, zy + dy
        if 0 <= x1 <= 2 and 0 <= y1 <= 2:
            p1 = [row.copy() for row in p]
            p1[zx][zy] = p1[x1][y1]
            p1[x1][y1] = 0
            n.append(p1)
    return n

def to_tuple(p):
    return tuple(map(tuple, p))

def bfs(start):
    visited = {to_tuple(start)}
    q = deque()
    q.append((start, 0))
    
    total = 0 
    count = defaultdict(int)
    dist = 0
    while len(q) > 0:
        s, dist = q.popleft()
        total += 1
        count[dist] += 1
        for n in neighbors(s):
            nt = to_tuple(n)
            if nt not in visited:
                visited.add(nt)
                q.append((n, dist+1))
    print(f'{total} states are reachable')
    print(f'largest distance = {dist}')
    
print(bfs([[1, 2, 3], [4, 5, 6], [7, 8, 0]]))
