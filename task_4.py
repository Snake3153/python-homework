def find_pairs(arr, target):
    """
    Находит все уникальные пары чисел в массиве,
    сумма которых равна target.
    """
    seen = set()
    pairs = set()
    for num in arr:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)
    return [list(p) for p in pairs]


if __name__ == "__main__":
    arr = [1, 5, 7, -1, 5, 3, 3]
    target = 6
    print("Массив:", arr)
    print("Целевая сумма:", target)
    print("Уникальные пары:", find_pairs(arr, target))
    # Вывод: [[1, 5], [-1, 7], [3, 3]]
