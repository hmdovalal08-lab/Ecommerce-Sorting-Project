
# =========================================
# E-COMMERCE SORTING ENGINE
# PERFORMANCE BENCHMARK
# =========================================

import random
import time
import csv

from sorting import insertion_sort, merge_sort, quick_sort


# Test oluna biləcək mehsul saylari
SIZES = [1000, 10000, 100000]

# Insertion Sort-un boyuk, siralanmamis
# massivlerde cox vaxt aparmasinin qarsisini aliriq.
MAX_INSERTION_N = 10000

algorithms = [
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort)
]


# Mehsul bazasi yaradir
def generate_products(n, data_type):

    rng = random.Random(42)

    products = []

    for i in range(n):

        if data_type == "Random":
            price = rng.randint(1, 100000)

        elif data_type == "Ascending":
            price = i + 1

        elif data_type == "Descending":
            price = n - i

        products.append({
            "name": f"Product {i + 1}",
            "price": price,
            "rating": 4.5
        })

    return products


# Bir alqoritmin isleme muddetini olcur
def measure_time(algorithm, products):

    start = time.perf_counter()

    result = algorithm(products)

    end = time.perf_counter()

    # Neticenin duzgun siralandigini yoxlayir
    for i in range(1, len(result)):
        assert result[i - 1]["price"] <= result[i]["price"]

    return (end - start) * 1000


# Benchmark prosesi
def run_benchmark():

    results = []

    data_types = ["Random", "Ascending", "Descending"]

    print("\n================================")
    print(" E-COMMERCE SORTING BENCHMARK")
    print("================================")

    for n in SIZES:

        for data_type in data_types:

            products = generate_products(n, data_type)

            print(f"\nMehsul sayi: {n}")
            print(f"Melumat novu: {data_type}")

            for name, algorithm in algorithms:

                # Boyuk random ve descending massivlerde
                # Insertion Sort-u avtomatik kecirik.
                if (name == "Insertion Sort"
                        and n > MAX_INSERTION_N
                        and data_type != "Ascending"):

                    print(f"{name}: SKIPPED (cox vaxt teleb edir)")

                    results.append([
                        name, data_type, n, "SKIPPED"
                    ])

                    continue

                duration = measure_time(algorithm, products)

                print(f"{name}: {duration:.3f} ms")

                results.append([
                    name, data_type, n, round(duration, 3)
                ])

    # Neticeleri CSV faylina yaziriq
    with open(
        "benchmark_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Algorithm",
            "Input Type",
            "N",
            "Time (ms)"
        ])

        writer.writerows(results)

    print("\n================================")
    print("Benchmark tamamlandi!")
    print("Neticeler benchmark_results.csv faylinda saxlanildi.")
    print("================================")


if __name__ == "__main__":
    run_benchmark()
