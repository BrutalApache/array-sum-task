def sum_negatives_between_min_max(arr):
    if len(arr) < 3:
        return 0

    min_idx = arr.index(min(arr))
    max_idx = arr.index(max(arr))

    start = min(min_idx, max_idx) + 1
    end = max(min_idx, max_idx)

    total_sum = 0
    for i in range(start, end):
        if arr[i] < 0:
            total_sum += arr[i]

    return total_sum


if __name__ == "__main__":
    n = int(input("Введите размерность массива N: "))
    array_a = []

    print("Введите элементы массива:")
    for i in range(n):
        element = int(input(f"Элемент [{i}]: "))
        array_a.append(element)

    result = sum_negatives_between_min_max(array_a)
    print(f"Исходный массив: {array_a}")
    print(f"Сумма отрицательных элементов между min и max: {result}")
