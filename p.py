# a = 20
# b = 28
# d = 2
# res = 1
# while a > 1 and b > 1:
#
#      if a % d == 0 and b % d != 0:
#          a = a // d
#
#      elif a % d != 0 and b % d == 0:
#          b = b // d
#
#      elif a % d == 0 and b % d == 0:          res = res * d
#          a = a // d
#          b = b // d
#
#      else:
#          d = d + 1
#
# print(res)
#
#
#
p = {}
def check(a):
   print(p)
   if a not in p:
       p[a] = 0
   elif a in p:
       p[a] = p[a] + 1

   print(p)

check("112-chrome")
# p = {}
#
# k = "111-chrome"
# p[k] = 0
#
# if '111-chrome' in p:
#     print("hello")
