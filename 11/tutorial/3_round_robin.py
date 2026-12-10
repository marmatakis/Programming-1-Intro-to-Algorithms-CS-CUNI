n, q = list(map(int, input().split()))
count = 0

queue = []

for i in range(n):
    inp = input().split()
    time = int(inp[1])
    queue.append([inp[0], time])

while len(queue) > 0:
    process = queue.pop(0)
    name = process[0]
    if process[1] - q <= 0:
        print(count, count+process[1], name, 0)
        count += process[1]
    elif process[1] - q > 0:
        process[1] -= q
        queue.append(process)
        print(count, count+q, name, process[1])
        count += q
