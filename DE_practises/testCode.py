arr = [10, 20, 30, 40, 20, 30]
# print("len(arr):", len(arr))

# Membership: in / not in
def find_dups(arr):
    dups = []
    for num in arr:
        if arr.count(num) > 1 and num not in dups:
            dups.append(num)
    return dups
print("find_dups(arr):", find_dups(arr))