# # m = 13
# # n = 4
# # k = 0
# # i = m-n
# # j = 1
# # close = 0
# # while j > 0:
# #     if m - j * 4 < i:
# #         i = m - j
# #         close = j * 4
# #         if m - 4 * j + 1 > i:
# #             break
# #     j = j+1
# #
# # print(close)
#
#
# def close(m,n):
#     k = 0
#     i = m - n
#     j = 1
#     cl = 0
#     while j > 0:
#         if m - j * 4 < i:
#             i = m - j
#             cl = j * 4
#             if m - 4 * j + 1 > i:
#                 print(cl)
#                 return 0
#         j = j + 1
#
# close(13,4)



def close(n, m):
    # Pehla closest multiple
    q = n // m
    print(q)
    first = q * m

    # Dusra closest multiple
    second = (q + 1) * m

    # Dono ka distance n se
    d1 = abs(n - first)
    d2 = abs(n - second)

    # Closest choose karo
    if d1 < d2:
        return first
    elif d2 < d1:
        return second
    else:
        # Agar dono equally close ho
        return first if abs(first) > abs(second) else second

print(close(13,4))