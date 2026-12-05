inp = list(map(int, input().split()))
h, k = inp[0], inp[1]

free_blocks = [(0, h)]
allocations = {}

for i in range(k):
    cmd = input().split()
    if cmd[0] == "ALLOC":
        n = int(cmd[1])
        found = False
        for i, block in enumerate(free_blocks):
            index = block[0]
            length = block[1]
            if length >= n:
                allocations[index] = n
                if length > n:
                    free_blocks[i] = (index+n, length-n)
                else:
                    free_blocks.pop(i)
                found = True
                print(index)
                break
        if not found:
            print(-1)
    elif cmd[0] == "FREE":
        p = int(cmd[1])
        size = allocations.pop(p)
        # print(size)
        free_blocks.append((p, size))
        free_blocks.sort()