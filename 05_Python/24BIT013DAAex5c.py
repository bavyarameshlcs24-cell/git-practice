import random
import time


def add_matrix(A, B):
    n = len(A)

    return [
        [A[i][j] + B[i][j] for j in range(n)]
        for i in range(n)
    ]


def subtract_matrix(A, B):
    n = len(A)

    return [
        [A[i][j] - B[i][j] for j in range(n)]
        for i in range(n)
    ]


def standard_multiply(A, B):
    n = len(A)

    C = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]

    return C


def strassen(A, B):
    n = len(A)

    if n == 1:
        return [[A[0][0] * B[0][0]]]

    mid = n // 2

    A11 = [row[:mid] for row in A[:mid]]
    A12 = [row[mid:] for row in A[:mid]]
    A21 = [row[:mid] for row in A[mid:]]
    A22 = [row[mid:] for row in A[mid:]]

    B11 = [row[:mid] for row in B[:mid]]
    B12 = [row[mid:] for row in B[:mid]]
    B21 = [row[:mid] for row in B[mid:]]
    B22 = [row[mid:] for row in B[mid:]]

    M1 = strassen(
        add_matrix(A11, A22),
        add_matrix(B11, B22)
    )

    M2 = strassen(
        add_matrix(A21, A22),
        B11
    )

    M3 = strassen(
        A11,
        subtract_matrix(B12, B22)
    )

    M4 = strassen(
        A22,
        subtract_matrix(B21, B11)
    )

    M5 = strassen(
        add_matrix(A11, A12),
        B22
    )

    M6 = strassen(
        subtract_matrix(A21, A11),
        add_matrix(B11, B12)
    )

    M7 = strassen(
        subtract_matrix(A12, A22),
        add_matrix(B21, B22)
    )

    C11 = add_matrix(
        subtract_matrix(
            add_matrix(M1, M4),
            M5
        ),
        M7
    )

    C12 = add_matrix(M3, M5)

    C21 = add_matrix(M2, M4)

    C22 = add_matrix(
        add_matrix(
            subtract_matrix(M1, M2),
            M3
        ),
        M6
    )

    C = []

    for i in range(mid):
        C.append(C11[i] + C12[i])

    for i in range(mid):
        C.append(C21[i] + C22[i])

    return C


def next_power_of_two(n):
    size = 1

    while size < n:
        size *= 2

    return size


def pad_matrix(A, size):
    n = len(A)

    padded = [
        [0] * size
        for _ in range(size)
    ]

    for i in range(n):
        for j in range(n):
            padded[i][j] = A[i][j]

    return padded


def strassen_padded(A, B):
    n = len(A)

    size = next_power_of_two(n)

    A_padded = pad_matrix(A, size)
    B_padded = pad_matrix(B, size)

    C_padded = strassen(A_padded, B_padded)

    C = [
        row[:n]
        for row in C_padded[:n]
    ]

    return C


def generate_matrix(n):
    return [
        [random.randint(1, 10) for _ in range(n)]
        for _ in range(n)
    ]


def benchmark(sizes):
    print("\nBenchmark Results")
    print("-" * 55)
    print("Size\tStandard(s)\tStrassen(s)")

    for n in sizes:
        A = generate_matrix(n)
        B = generate_matrix(n)

        start = time.perf_counter()
        standard_multiply(A, B)
        standard_time = time.perf_counter() - start

        start = time.perf_counter()
        strassen_padded(A, B)
        strassen_time = time.perf_counter() - start

        print(
            f"{n}\t{standard_time:.6f}\t{strassen_time:.6f}"
        )


A = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

B = [
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
]

result = strassen_padded(A, B)

print("3x3 Result:", result)


sizes = [32, 64, 128]

benchmark(sizes)