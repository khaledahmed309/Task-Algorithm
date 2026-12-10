def insertion_sort(arr, left, right):
    comparisons = 0
    shifts = 0
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
    return comparisons, shifts

def merge(arr, left, mid, right):
    temp = []
    i = left
    j = mid + 1
    comparisons = 0
    
    while i <= mid and j <= right:
        comparisons += 1
        if arr[i] <= arr[j]:
            temp.append(arr[i])
            i += 1
        else:
            temp.append(arr[j])
            j += 1
            
    while i <= mid:
        temp.append(arr[i])
        i += 1
    while j <= right:
        temp.append(arr[j])
        j += 1
        
    for idx, val in enumerate(temp):
        arr[left + idx] = val
        
    return comparisons

def hybrid_sort(arr, left, right, threshold):
    total_comp = 0
    total_shifts = 0
    
    if (right - left + 1) <= threshold:
        c, s = insertion_sort(arr, left, right)
        return c, s
    
    if left < right:
        mid = (left + right) // 2
        c1, s1 = hybrid_sort(arr, left, mid, threshold)
        c2, s2 = hybrid_sort(arr, mid + 1, right, threshold)
        c3 = merge(arr, left, mid, right)
        
        total_comp = c1 + c2 + c3
        total_shifts = s1 + s2
        
    return total_comp, total_shifts

original_data = [38, 27, 43, 3, 9, 82, 10, 19, 50, 2, 15, 7]

print("original array:", original_data)
print("-" * 60)

threshold_values = [2, 4, 8]

for k in threshold_values:
    
    arr_copy = list(original_data)
    
    comps, shifts = hybrid_sort(arr_copy, 0, len(arr_copy) - 1, k)
    
    print(experimental_result := f"Cutoff when k = {k}:")
    print(f" array: {arr_copy}")
    print(f" comps = {comps} | shifts = {shifts}")
    print("-" * 60)