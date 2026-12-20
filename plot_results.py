
# =========================================
# E-COMMERCE SORTING ENGINE
# PERFORMANCE GRAPH
# =========================================

import csv
import matplotlib.pyplot as plt

algorithms = [
    "Insertion Sort",
    "Merge Sort",
    "Quick Sort"
]

input_types = [
    "Random",
    "Ascending",
    "Descending"
]

with open(
    "benchmark_results.csv",
    "r",
    encoding="utf-8"
) as file:

    reader = csv.DictReader(file)
    data = list(reader)


for input_type in input_types:

    plt.figure(figsize=(9, 5))

    for algorithm in algorithms:

        sizes = []
        times = []

        for row in data:

            if (row["Algorithm"] == algorithm
                and row["Input Type"] == input_type
                and row["Time (ms)"] != "SKIPPED"):

                sizes.append(int(row["N"]))
                times.append(float(row["Time (ms)"]))

        if sizes:
            plt.plot(
                sizes,
                times,
                marker="o",
                label=algorithm
            )

    plt.title(f"Sorting Performance - {input_type}")
    plt.xlabel("Number of Products (N)")
    plt.ylabel("Execution Time (ms)")
    plt.legend()
    plt.grid(True)

    plt.savefig(f"{input_type.lower()}_graph.png")

    plt.close()

print("3 qrafik ugurla yaradildi!")
