
def max_heap(arr, length, root):
    biggest = root
    l = 2 * root + 1
    r = 2 * root + 2

    if l < length and arr[l] > arr[biggest]:
        biggest = l

    if r < length and arr[r] > arr[biggest]:
        biggest = r

    if biggest != root:
        arr[root], arr[biggest] = arr[biggest], arr[root]
        max_heap(arr, length, biggest)


def make_heap(arr):
    length = len(arr)

    start = length // 2 - 1
    while start >= 0:
        max_heap(arr, length, start)
        start -= 1

    return arr


def heap_sort_steps(arr):
    length = len(arr)
    print(f"original array: {arr}")

    history = []

    for j in range(length - 1, length - 3, -1):
        temp = arr[0]
        arr[0] = arr[j]
        arr[j] = temp

        max_heap(arr, j, 0)
        history += [arr[:]]

    return history


def add_to_heap(arr, number):
    arr.append(number)
    pos = len(arr) - 1

    while pos != 0:
        parent = (pos - 1) // 2

        if arr[pos] > arr[parent]:
            arr[pos], arr[parent] = arr[parent], arr[pos]
            pos = parent
        else:
            break

    return arr


arr5 = [3, 9, 2, 1, 4, 5]
result5 = make_heap(arr5)
print(f"Max-Heap: {result5}")


arr6 = [16, 14, 10, 8, 7, 9, 3, 2, 4, 1]
trace_results = heap_sort_steps(arr6)

print(f"Iteration 1: {trace_results[0]}")
print(f"Iteration 2: {trace_results[1]}")


heap7 = [16, 14, 10, 8, 7, 9, 3]
result7 = add_to_heap(heap7, 15)

print(f"array after adding 15: {result7}")
