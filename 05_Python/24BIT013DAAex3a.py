def max_subarray_brute_force(arr):
    max_sum = float('-inf')

    for i in range(len(arr)):
        current_sum = 0

        for j in range(i, len(arr)):
            current_sum += arr[j]

            if current_sum > max_sum:
                max_sum = current_sum

    return max_sum


arr = list(map(int, input("Enter array: ").split()))

result = max_subarray_brute_force(arr)

print("Maximum subarray sum:", result)