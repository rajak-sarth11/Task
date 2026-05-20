# def factorial(a):
#     if a == 1:
#         return 1
#     else:
#         return a * factorial(a-1)
#
# print(factorial(4))

# lt = [1,2,3,4,5]
# a = list(map(lambda x: x*x, lt))
# print(a)
#
# print(list(filter(lambda x: x % 2 == 0,lt)))
#
# from functools import reduce
# print(reduce(lambda x, y: x+y,lt))


lis = [2, 6, 3, 5, 7, 4, 9]
new = [r*r for r in lis]
print(new)