processes = [
    ['P1', 10],
    ['P2', 20],
    ['P3', 30]
]

for p in processes:
    total_time = p[1]

    p.append(total_time * 0.20)  # Initial I/O
    p.append(total_time * 0.70)  # CPU computation
    p.append(total_time * 0.10)  # Final I/O


print("=" * 50)
print("PROCESS EXECUTION DETAILS")
print("=" * 50)

for p in processes:
    print(
        f"{p[0]}: "
        f"Initial I/O = {p[2]:.0f}, "
        f"CPU Burst = {p[3]:.0f}, "
        f"Final I/O = {p[4]:.0f}"
    )

cpu_start = 2

total_cpu_time = 7 + 14 + 21

cpu_finish = cpu_start + total_cpu_time

total_completion_time = cpu_finish + 3

cpu_idle_time = total_completion_time - total_cpu_time

idle_percentage = (
    cpu_idle_time / total_completion_time
) * 100


print("\nCPU Timeline:")
print(
    "| IDLE (0-2) | "
    "P1 (2-9) | "
    "P2 (9-23) | "
    "P3 (23-44) | "
    "IDLE (44-47) |"
)

print("\n" + "=" * 50)
print("RESULT")
print("=" * 50)

print(
    f"Total CPU Busy Time     : "
    f"{total_cpu_time:.0f} units"
)

print(
    f"Total CPU Idle Time     : "
    f"{cpu_idle_time:.0f} units"
)

print(
    f"Total Completion Time   : "
    f"{total_completion_time:.0f} units"
)

print(
    f"CPU Idle Percentage     : "
    f"{idle_percentage:.2f}%"
)