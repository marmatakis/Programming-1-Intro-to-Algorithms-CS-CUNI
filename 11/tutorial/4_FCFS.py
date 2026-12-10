n = int(input())
time = 0

queue = []

for i in range(n):
    inp = input().split()
    queue.append([int(inp[1]), i, int(inp[2]), inp[0]])

queue.sort()

for item in queue:
    name, arrival, burst = item[3], item[0], item[2]
    start = max(time, arrival)
    finish = start + burst
    print(name, start, finish, start-arrival, finish-arrival)
    time = start + burst