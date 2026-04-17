def ortacha_qiymat(list1, list2):
    result = []
    for a, b in zip(list1, list2):
        result.append((a + b) / 2)
    return result

list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9, 10]
print(ortacha_qiymat(list1, list2))
