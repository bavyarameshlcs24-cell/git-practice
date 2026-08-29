import random
import string
import time

text = ''.join(random.choices(string.ascii_lowercase, k=10000))

patterns = input("Enter patterns separated by space: ").split()

def brute_force(text, pattern):
    n = len(text)
    m = len(pattern)

    for i in range(n - m + 1):
        j = 0

        while j < m and text[i + j] == pattern[j]:
            j += 1

        if j == m:
            return i

    return -1

start = time.time()

for p in patterns:
    brute_force(text, p)

brute_time = time.time() - start

start = time.time()

for p in patterns:
    text.find(p)

builtin_time = time.time() - start

print("Brute-force time :", brute_time)
print("Built-in time    :", builtin_time)

if brute_time > builtin_time:
    print("Built-in search is faster.")
else:
    print("Brute-force search is faster.")