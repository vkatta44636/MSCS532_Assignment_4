import random
import time
from heapsort import heap_sort


def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr)//2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr)//2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []

    i = j = 0

    while i < len(left) and j < len(right):

        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


sizes = [1000, 5000, 10000]

for size in sizes:

    data = random.sample(range(size*10), size)

    arr1 = data.copy()
    arr2 = data.copy()
    arr3 = data.copy()

    start = time.perf_counter()
    heap_sort(arr1)
    heap = time.perf_counter() - start

    start = time.perf_counter()
    quick_sort(arr2)
    quick = time.perf_counter() - start

    start = time.perf_counter()
    merge_sort(arr3)
    merge = time.perf_counter() - start

    print(f"\nSize = {size}")
    print(f"HeapSort : {heap:.5f}")
    print(f"QuickSort: {quick:.5f}")
    print(f"MergeSort: {merge:.5f}")