def deco(fun):
    def wrap(a,b ):
        result = fun(a,b)
        return result
    return wrap



@deco
def method(a,b):
    return 2*(a+b)



print(method(10,20))

# 1️⃣ Time Measure (Simple)

# Question:
# Decorator banao jo bataye function ko execute hone me kitna time laga.

# @time_calc
# def add(a, b):
#     return a + b

import time
def decorator(fun):
    def wrapper(a,b):
        start = time.perf_counter()
        result = fun(a,b)
        end = time.perf_counter()
        print(end-start)
        return result
    return wrapper
@decorator
def add(a,b):
    return a+b
print(add(10,20))


# @count_calls
# def square(n):
#     return n * n
# Call Count
def dec(fun):
    cnt = 0
    def wrap(n):
        nonlocal cnt
        print("Entered")
        cnt = cnt + 1
        r=fun(n)
        return [r,cnt]
    return wrap    
 



@dec
def sqr(n):
    return n*n

print(sqr(5))
print(sqr(5))      
print(sqr(6))