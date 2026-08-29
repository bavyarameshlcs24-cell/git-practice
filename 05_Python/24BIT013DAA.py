def staircase_recursive(n):
    if n == 0:
        return 1
    if n < 0:
        return 0
    return (staircase_recursive(n - 1) +
            staircase_recursive(n - 2) +
            staircase_recursive(n - 3))

def staircase_iterative(n):
    if n == 0:
        return 1
    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        if i >= 1:
            dp[i] += dp[i - 1]
        if i >= 2:
            dp[i] += dp[i - 2]
        if i >= 3:
            dp[i] += dp[i - 3]

    return dp[n]

n = int(input("Enter number of stairs: "))

print("Ways (Recursive) :", staircase_recursive(n))
print("Ways (Iterative) :", staircase_iterative(n))