import time
import psutil
import os

numbers = list(range(1, 1000001))
process = psutil.Process(os.getpid())

REPETITIONS = 100

print("GREEN COMPUTING - REPEATED ALGORITHM TEST")
print("-----------------------------------------")

# Method A: Normal Loop

cpu_before = process.cpu_times().user
start = time.perf_counter()

for _ in range(REPETITIONS):
    total_a = 0
    for number in numbers:
        total_a += number

time_a = time.perf_counter() - start
cpu_a = process.cpu_times().user - cpu_before

# Method B: Built-in Sum

cpu_before = process.cpu_times().user
start = time.perf_counter()

for _ in range(REPETITIONS):
    total_b = sum(numbers)

time_b = time.perf_counter() - start
cpu_b = process.cpu_times().user - cpu_before

print("\nMETHOD A: Normal Loop")
print("Result:", total_a)
print("Total Time:", time_a, "seconds")
print("CPU Time:", cpu_a, "seconds")

print("\nMETHOD B: Built-in Sum")
print("Result:", total_b)
print("Total Time:", time_b, "seconds")
print("CPU Time:", cpu_b, "seconds")

print("\nSPEEDUP:", round(time_a / time_b, 2), "times")

print("RESULTS MATCH:", total_a == total_b)
