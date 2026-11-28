import time

workloads = {
    "Small": 100000,
    "Medium": 1000000,
    "Large": 5000000
}

print("Python Workload Experiment")
print("--------------------------")

for name, number in workloads.items():
    start = time.perf_counter()

    total = 0
    for i in range(number):
        total += i

    end = time.perf_counter()
    elapsed = end - start

    print(name, "workload:", round(elapsed, 4), "seconds")
