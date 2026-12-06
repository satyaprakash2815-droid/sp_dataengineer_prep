arr = [10, 20, 30, 40, 20, 30]
def find_dups(arr):
    seen = set()
    dups = []
    for num in arr:
        if num not in seen:
            seen.add(num)
        else:
            dups.append(num)
    return dups
print("find_dups(arr):", find_dups(arr))