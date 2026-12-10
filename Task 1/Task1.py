
def insertion_sort(numbers):
    values = numbers.copy()
    compare_count = 0
    shift_count = 0

    print(f"array: {values}\n" + "-" * 40)

    for step in range(1, len(values)):
        current = values[step]
        position = step - 1

        print(f"Pass j = {step} | key = {current}")

        while position >= 0 and values[position] > current:
            compare_count += 1
            values[position + 1] = values[position]
            shift_count += 1
            position -= 1

        if position >= 0:
            compare_count += 1

        values[position + 1] = current

        print(f"array after: {values}")
        print("-" * 40)

    return values, compare_count, shift_count


test_array = [7, 3, 9, 2, 5]

final_array, comparisons, shifts = insertion_sort(test_array)

print(f"sorted array: {final_array}")
print(f"Comparisons: {comparisons}")
print(f"Shifts: {shifts}")
