def remove_duplicates(arr):
    seen = set()
    result = []
    for item in arr:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


if __name__ == "__main__":
    original = [1, 2, 2, 3, 4, 4, 5, 1, 6, 3]
    print("Исходный массив:", original)
    print("Без дубликатов: ", remove_duplicates(original))
    