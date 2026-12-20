

from sorting import insertion_sort, merge_sort, quick_sort


# Test ucun mehsullar
def create_products(prices):

    products = []

    for i, price in enumerate(prices):

        products.append({
            "name": f"Product {i + 1}",
            "price": price,
            "rating": 4.5
        })

    return products


# Alqoritmleri saxlayiriq
algorithms = [
    ("Insertion Sort", insertion_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort)
]


def test_empty():

    products = []

    for name, algorithm in algorithms:
        assert algorithm(products) == []

    print("Test 1: Bos massiv - PASS")



def test_single():

    products = create_products([100])

    for name, algorithm in algorithms:
        result = algorithm(products)
        assert result[0]["price"] == 100

    print("Test 2: Tek element - PASS")



def test_duplicates():

    products = create_products([50, 20, 50, 10, 20])

    expected = [10, 20, 20, 50, 50]

    for name, algorithm in algorithms:

        result = algorithm(products)
        actual = [p["price"] for p in result]

        assert actual == expected

    print("Test 3: Tekrarlanan qiymetler - PASS")



def test_negative_zero():

    products = create_products([0, -10, 20, -5])

    expected = [-10, -5, 0, 20]

    for name, algorithm in algorithms:

        result = algorithm(products)
        actual = [p["price"] for p in result]

        assert actual == expected

    print("Test 4: Menfi ve sifir qiymetler - PASS")



def test_sorted():

    products = create_products([10, 20, 30, 40, 50])

    expected = [10, 20, 30, 40, 50]

    for name, algorithm in algorithms:

        result = algorithm(products)
        actual = [p["price"] for p in result]

        assert actual == expected

    print("Test 5: Artiq siralanmis massiv - PASS")



def test_reverse():

    products = create_products([50, 40, 30, 20, 10])

    expected = [10, 20, 30, 40, 50]

    for name, algorithm in algorithms:

        result = algorithm(products)
        actual = [p["price"] for p in result]

        assert actual == expected

    print("Test 6: Ters siralanmis massiv - PASS")


# Butun testleri ise saliriq
if __name__ == "__main__":

    test_empty()
    test_single()
    test_duplicates()
    test_negative_zero()
    test_sorted()
    test_reverse()

    print("\nButun testler ugurla tamamlandi!")
