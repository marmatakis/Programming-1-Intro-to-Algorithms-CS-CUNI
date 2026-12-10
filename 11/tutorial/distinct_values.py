n, k = list(map(int, input().split()))

inp = input().split()

letter_window = {}
last_letter = ""
res = []
for count, item in enumerate(inp, start=1):
    if item not in letter_window:
        letter_window[item] = 1
    else:
        letter_window[item] += 1
    if count > k:
        letter_window[last_letter] -= 1
        if letter_window[last_letter] == 0:
            del letter_window[last_letter]
    if count < k:
        continue
    last_letter = inp[count -k]
    
    res.append(str(len(letter_window)))
    
print(" ".join(res))