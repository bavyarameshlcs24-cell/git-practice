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


test_cases = [
    [-8, -3, -6, -2, -5, -4],
    [5],
    []
]

for arr in test_cases:
    try:
        result = max_subarray_divide_conquer(arr)
        print(f"{arr} -> {result}")
    except ValueError as e:
        print(f"{arr} -> Error: {e}")