n = int(input())
count = 0
for i in range(n):
    inp = input().split()
    time = int(inp[1])
    print(inp[0], count, count+time, count, count+time)
    count += time