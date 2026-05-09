import time

# ---------------- Selection Sort ----------------
def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a

# ---------------- Bubble Sort ----------------
def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

# ---------------- Quick Sort ----------------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# ---------------- Merge Sort ----------------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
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

# ---------------- Timing Function ----------------
def measure_time(func, arr):
    total_time = 0
    for _ in range(3):  # run 3 times
        start = time.time()
        func(arr)
        end = time.time()
        total_time += (end - start)
    return total_time / 3  # average time

# ---------------- Output / Experiment Section ----------------
def main():
    test_cases = {
        "Size 5 Sorted": list(range(1, 6)),
        "Size 5 Reverse": list(range(5, 0, -1)),
        "Size 100 Sorted": list(range(1, 101)),
        "Size 100 Reverse": list(range(100, 0, -1))
    }

    algorithms = {
        "Selection Sort": selection_sort,
        "Bubble Sort": bubble_sort,
        "Quick Sort": quick_sort,
        "Merge Sort": merge_sort
    }

    print("\nEmpirical Analysis of Sorting Algorithms")
    print("-" * 60)

    for case_name, array in test_cases.items():
        print(f"\nInput Case: {case_name}")
        for algo_name, algo_func in algorithms.items():
            avg_time = measure_time(algo_func, array)
            print(f"{algo_name:<15} → {avg_time:.6f} seconds")

if __name__ == "__main__":
    main()