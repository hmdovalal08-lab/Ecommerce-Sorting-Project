
def insertion_sort(products):

    arr = products.copy()

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j]["price"] > key["price"]:

            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# 2. MERGE SORT
def merge_sort(products):

    if len(products) <= 1:
        return products.copy()

    middle = len(products) // 2

    left = merge_sort(products[:middle])
    right = merge_sort(products[middle:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i]["price"] <= right[j]["price"]:

            result.append(left[i])
            i += 1

        else:

            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# 3. QUICK SORT
def quick_sort(products):

    if len(products) <= 1:
        return products.copy()

    pivot = products[len(products) // 2]["price"]

    less = []
    equal = []
    greater = []

    for product in products:

        if product["price"] < pivot:
            less.append(product)

        elif product["price"] == pivot:
            equal.append(product)

        else:
            greater.append(product)

    return quick_sort(less) + equal + quick_sort(greater)
