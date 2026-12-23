import os

s = open("/input/palindrome.in").read().strip()
t = "#" + "#".join(s) + "#"
n = len(t)
p = [0] * n
c = r = 0
for i in range(n):
    if i < r:
        p[i] = min(r - i, p[2 * c - i])
    while i - p[i] - 1 >= 0 and i + p[i] + 1 < n and t[i - p[i] - 1] == t[i + p[i] + 1]:
        p[i] += 1
    if i + p[i] > r:
        c, r = i, i + p[i]
length = max(p) if p else 0
center = p.index(length) if p else 0
start = (center - length) // 2
best = s[start:start + length]
os.makedirs("/output", exist_ok=True)
open("/output/palindrome.out", "w").write(best + "\n")
