def max_subarray_divide_conquer(arr):
    if not arr:
        raise ValueError("Array must not be empty")

    def solve(low, high):
        # Base case
        if low == high:
            return arr[low], low, high

        mid = (low + high) // 2

        left_sum, left_start, left_end = solve(low, mid)

        right_sum, right_start, right_end = solve(mid + 1, high)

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

        cross_sum = best_left_sum + best_right_sum

        if left_sum >= right_sum and left_sum >= cross_sum:
            return left_sum, left_start, left_end

        elif right_sum >= left_sum and right_sum >= cross_sum:
            return right_sum, right_start, right_end

        else:
            return cross_sum, best_left_index, best_right_index

    return solve(0, len(arr) - 1)


arr = list(map(int, input("Enter array: ").split()))

try:
    max_sum, start, end = max_subarray_divide_conquer(arr)

    print("Maximum subarray sum:", max_sum)
    print("Subarray:", arr[start:end + 1])
    print(f"(indices {start} to {end})")

except ValueError as e:
    print("Error:", e)
