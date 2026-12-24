def is_palindrome(n):
    # if n>0:
    #     return n==n[::-1]
    return str(n) == str(n)[::-1]

print(is_palindrome(121))