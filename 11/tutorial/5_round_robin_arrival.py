n, q = list(map(int, input().split()))
time = 0

queue = []
processes = []

order = []

for i in range(n):
    inp = input().split()
    order.append(inp[0])
    processes.append([int(inp[1]), i, int(inp[2]), inp[0], int(inp[2]), 0])

processes.sort()

res = {}

while len(queue) > 0 or len(processes) > 0:
    if len(queue) == 0:
        time = max(time, processes[0][0])
    
    while len(processes) > 0 and processes[0][0] <= time:
        queue.append(processes.pop(0))
    
    process = queue.pop(0)
    name, arrival, burst = process[3], process[0], process[2]
    if burst - q <= 0:
        time += burst
        process[5] = time
        res[name] = [name, str(time), str(time- arrival - process[4]), str(time - arrival)]
    elif burst - q > 0:
        process[2] -= q
        time += q
        while len(processes) > 0 and processes[0][0] <= time:
            queue.append(processes.pop(0))
        queue.append(process)

for item in order:
    print(" ".join(res[item]))
