# import time
# def deco(fun):
#     start = time.perf_counter()
#     def wrapper():
#         print("Welcome to the deco function")
#         fun()
#     end = time.perf_counter()
#     total = end - start  
#     print(total) 
#     return wrapper    

# @deco
# def greek():
#     print("Hi")


# greek()
# 
def calculate(fun):
    def wrapper(a,b):
        result = fun(a,b)
        return result
    return wrapper

@calculate
def add(a,b):
    return a+b


print(add(20,30))