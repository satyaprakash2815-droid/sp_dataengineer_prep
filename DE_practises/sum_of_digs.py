def sumOfDigts(num):
    if num<0:
        raise ValueError("Please proceed with a possitive number")
    sum=0
    for d in str(num):
        sum+=int(d)
    return sum

print(sumOfDigts(587))