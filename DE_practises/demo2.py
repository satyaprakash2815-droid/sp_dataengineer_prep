arr = [10, 20, 30, 40, 20, 30]
def non_repeated(arr):
    non_repeated = []
    for num in arr:
        if arr.count(num) == 1:
            non_repeated.append(num)
    return non_repeated

print("non_repeated(arr):", non_repeated(arr))