n = int(input())

objects = {}
roots = set()

for i in range(n):
    inp = input().split()
    if inp[0] == "NEW":
        ID = inp[1]
        k = int(inp[2])
        t = []
        for i in range(k):
            t.append(inp[3+i])
        objects[ID] = t
    if inp[0] == "ROOT":
        roots.add(inp[1])
    if inp[0] == "UNROOT":
        roots.remove(inp[1])
    if inp[0] == "GC":
        visited = set(roots)
        stack = list(roots)
        while len(stack) > 0:
            item = stack.pop()
            for obj in objects[item]:
                if obj in visited: continue
                visited.add(obj)
                stack.append(obj)
        collected = 0
        for item in list(objects):
            if item in visited: continue
            del objects[item]
            collected += 1
        print(collected)
            
    if inp[0] == "COUNT":
        print(len(objects))
    if inp[0] == "LIVE":
        if len(objects) == 0:
            print("EMPTY")
            continue
        t = []
        for item in objects:
            t.append(str(item))
        t.sort()
        print(" ".join(t))