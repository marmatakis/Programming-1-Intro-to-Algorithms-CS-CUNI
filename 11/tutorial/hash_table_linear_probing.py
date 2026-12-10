m, q = list(map(int, input().split()))

hash_table = [""] * m

for i in range(q):
    inp = input().split()
    cmd = inp[0]
    x = int(inp[1])
    
    if cmd == "ADD":
        ans = -1
        tomb = -1
        for step in range(m):
            index = (x + step) % m
            if hash_table[index] == x:
                ans = index
                break
            if hash_table[index]== "X" and tomb == -1:
                tomb = index
            if hash_table[index] == "":
                if tomb != -1:
                    index = tomb
                hash_table[index] = x
                ans = index
                break
        if ans == -1 and tomb != -1:
            hash_table[tomb] = x
            ans = tomb
        print(ans)
    elif cmd == "FIND":
        ans = -1
        for step in range(m):
            index = (x + step) % m
            if hash_table[index] == x:
                ans = index
                break
            if hash_table[index] == "":
                break
        print(ans)
    elif cmd == "DEL":
        for step in range(m):
            index = (x + step) % m
            if hash_table[index] == x:
                hash_table[index] = "X"
                break
            if hash_table[index] == "":
                break
            