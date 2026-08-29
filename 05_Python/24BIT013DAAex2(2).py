text = input("Enter text: ")
pattern = input("Enter pattern: ")

text = text.lower()
pattern = pattern.lower()

n = len(text)
m = len(pattern)

matches = []
comparisons = 0

for i in range(n - m + 1):
    match = True
    for j in range(m):
        comparisons += 1
        if text[i + j] != pattern[j]:
            match = False
            break
    if match:
        matches.append(i)

print("Matches:", matches)
print("Comparisons:", comparisons)