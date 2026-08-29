import random
import time


def max_subarray_divide_conquer(arr):
    if not arr:
        raise ValueError("Array must not be empty")

    def solve(low, high):
        if low == high:
            return arr[low], low, high

        mid = (low + high) // 2

        left = solve(low, mid)
        right = solve(mid + 1, high)

        current_sum = 0
        best_left_sum = float('-inf')
        best_left_index = mid

        for i in range(mid, low - 1, -1):
            current_sum += arr[i]

            if current_sum > best_left_sum:
                best_left_sum = current_sum
                best_left_index = i

        # Maximum prefix of right half
        current_sum = 0
        best_right_sum = float('-inf')
        best_right_index = mid + 1

        for j in range(mid + 1, high + 1):
            current_sum += arr[j]

            if current_sum > best_right_sum:
                best_right_sum = current_sum
                best_right_index = j

        cross = (
            best_left_sum + best_right_sum,
            best_left_index,
            best_right_index
        )

        return max(left, right, cross, key=lambda x: x[0])

    return solve(0, len(arr) - 1)


def kadane(arr):
    if not arr:
        raise ValueError("Array must not be empty")

    current_sum = arr[0]
    max_sum = arr[0]

    current_start = 0
    best_start = 0
    best_end = 0

    for i in range(1, len(arr)):
        if current_sum + arr[i] < arr[i]:
            current_sum = arr[i]
            current_start = i
        else:
            current_sum += arr[i]

        if current_sum > max_sum:
            max_sum = current_sum
            best_start = current_start
            best_end = i

    return max_sum, best_start, best_end


random.seed(42)

sizes = [10, 1000, 10000, 100000]
for n in sizes:
    arr = [random.randint(-100, 100) for _ in range(n)]

    start = time.perf_counter()
    dc_result = max_subarray_divide_conquer(arr)
    dc_time = time.perf_counter() - start

    start = time.perf_counter()
    kadane_result = kadane(arr)
    kadane_time = time.perf_counter() - start

    print(f"n={n}: D&C={dc_time:.6f}s, "
          f"Kadane={kadane_time:.6f}s")
    print("Results identical:",
          dc_result[0] == kadane_result[0])