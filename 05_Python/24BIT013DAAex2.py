def brute_force_search(text, pattern):
    n = len(text)
    m = len(pattern)

    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        if j == m:
            return i

    return -1

text = input("Enter text: ")
pattern = input("Enter pattern: ")

index = brute_force_search(text, pattern)

print("Pattern found at index:", index)