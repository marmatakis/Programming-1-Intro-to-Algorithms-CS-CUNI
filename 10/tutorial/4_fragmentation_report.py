inp = list(map(int, input().split()))
h, k = inp[0], inp[1]

free_blocks = [(0, h)]
allocations = {}

def coalesce(blocks):
    blocks.sort()
    i = 1
    while i <= len(blocks):
        if i >= len(blocks):
            break
        b1 = blocks[i-1]
        b2 = blocks[i]
        b1start, b1len = b1[0], b1[1]
        b2start, b2len = b2[0], b2[1]
        
        if b1start + b1len == b2start:
            blocks[i-1] = (b1start, b1len+b2len)
            blocks.pop(i)
        else:
            i += 1
    return blocks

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
        free_blocks = coalesce(free_blocks)
    elif cmd[0] == "STAT":
        t = 0
        l = 0
        b = len(free_blocks)
        for item in free_blocks:
            l = max(l, item[1])
            t += item[1]
        print(f'TOTAL {t} LARGEST {l} BLOCKS {b}')
        