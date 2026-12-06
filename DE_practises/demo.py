arr = [10, 20, 30, 40, 20, 30]
def largest_num(arr):
    largest = arr[0]
    for num in arr:
        if num > largest:
            largest = num
    return largest

print("largest_num(arr):", largest_num(arr))