def fibonacci(n):
    if n<0:
        raise ValueError("Input should be a positive integer.")
    a,b=0,1
    for _ in range(n):
        print(a, end=" ")
        a, b= b, a+b
        # yield a

fibonacci(8)