import os

s = open("/input/palindrome.in").read().strip()
best = ""
for c in range(len(s)):
    for lo, hi in ((c, c), (c, c + 1)):
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            lo -= 1
            hi += 1
        cand = s[lo + 1:hi]
        if len(cand) > len(best):
            best = cand
os.makedirs("/output", exist_ok=True)
open("/output/palindrome.out", "w").write(best + "\n")
