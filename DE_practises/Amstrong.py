def amstrong(n):
    dig=str(n)
    power=len(dig)
    if n<0:
        raise ValueError("please enter valid number")
    sum = 0
    for d in dig :
        sum+=int(d)**power
    return sum==n
print(amstrong(153))

