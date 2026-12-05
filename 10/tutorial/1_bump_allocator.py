inp = list(map(int, input().split()))
h, k = inp[0], inp[1]

next_free = 0

for i in range(k):
    cmd = input().split()
    if cmd[0] == "STATUS":
        print(f'USED {next_free} FREE {h-next_free}')
    
    if cmd[0] == "ALLOC":
        if int(cmd[1]) + next_free > h:
            print(-1)
        else:
            print(next_free)
            next_free += int(cmd[1])