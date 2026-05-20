

# ✅ 50 Easy LeetCode Questions (with links)
# 📊 Array / Hash Table / Two Pointers

# https://leetcode.com/problems/two-sum/✅

# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/✅

# https://leetcode.com/problems/contains-duplicate/📊

# https://leetcode.com/problems/missing-number/✅

# https://leetcode.com/problems/intersection-of-two-arrays-ii/✅

# https://leetcode.com/problems/move-zeroes/✅

# https://leetcode.com/problems/plus-one/✅

# https://leetcode.com/problems/valid-sudoku/📊

# https://leetcode.com/problems/single-number/✅

# https://leetcode.com/problems/rotate-array/✅

# 🔤 Strings

# https://leetcode.com/problems/valid-anagram/✅

# https://leetcode.com/problems/valid-parentheses/

# https://leetcode.com/problems/implement-strstr/
    
# https://leetcode.com/problems/reverse-string/✅

# https://leetcode.com/problems/palindrome-number/✅

# https://leetcode.com/problems/first-unique-character-in-a-string/

# https://leetcode.com/problems/longest-common-prefix/

# https://leetcode.com/problems/string-to-integer-atoi/

# https://leetcode.com/problems/length-of-last-word/

# https://leetcode.com/problems/reverse-vowels-of-a-string/

# 🔢 Math / Logic

# https://leetcode.com/problems/fizz-buzz/

# https://leetcode.com/problems/climbing-stairs/

# https://leetcode.com/problems/power-of-two/

# https://leetcode.com/problems/add-binary/

# https://leetcode.com/problems/sqrtx/

# https://leetcode.com/problems/count-primes/

# https://leetcode.com/problems/roman-to-integer/

# https://leetcode.com/problems/majority-element/

# https://leetcode.com/problems/happy-number/        

# https://leetcode.com/problems/ugly-number/

# 🔗 Linked List

# https://leetcode.com/problems/reverse-linked-list/

# https://leetcode.com/problems/merge-two-sorted-lists/

# https://leetcode.com/problems/linked-list-cycle/

# https://leetcode.com/problems/middle-of-the-linked-list/

# https://leetcode.com/problems/remove-linked-list-elements/

# https://leetcode.com/problems/intersection-of-two-linked-lists/

# https://leetcode.com/problems/palindrome-linked-list/

# https://leetcode.com/problems/remove-nth-node-from-end-of-list/

# https://leetcode.com/problems/reorder-list/

# https://leetcode.com/problems/split-linked-list-in-parts/

# Note: Linked list set includes some that are easy or very beginner‑friendly.

# 📦 Other Common Patterns

# https://leetcode.com/problems/valid-palindrome/

# https://leetcode.com/problems/maximum-subarray/

# https://leetcode.com/problems/contains-duplicate-ii/

# https://leetcode.com/problems/is-subsequence/

# https://leetcode.com/problems/house-robber/

# https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/

# https://leetcode.com/problems/majority-element-ii/

# https://leetcode.com/problems/jewels-and-stones/

# https://leetcode.com/problems/random-pick-index/

# https://leetcode.com/problems/keyboard-row/
# list = [6, 4, 3, 9, 8, 7, 2,8,4,5,4,2]
# first_highest = 0
# second_highest = 0
# for i in range(0, len(list)):
#     if list[i]> first_highest:
#         second_highest = first_highest
#         first_highest = list[i]
#     elif list[i] > second_highest and list[i] != first_highest:
#         second_highest = list[i]
# print(second_highest)

#
# list = [2, 0, 9, 0, 6, 3, 0, 6, 0]
# count = 0
# for i in range(0, len(list)):
#     if list[i] != 0:
#         list[count] = list[i]
#         count = count + 1
# for j in range(count, len(list)):
#     list.pop()
# print(list)

# list = [0, 1, 0, 3, 0, 2]
# count = 0
# for i in range(0, len(list)):
#     if list[i] != 0:
#         list[count] = list[i]
#         count = count + 1
# for k in range(count, len(list)):
#     list[k] = 0
# print(list)
#
#
# print(list)
# 10101010
# 01010101
# 10101010
# 01010101

# for i in range(1,5):
#     for k in range(0,4):
#       if i % 2 == 0:
#         print("01", end="")
#
#       else:
#           print("10",end="")
#     print("")

# arr = [2,4,1,2,4,6,7,6,8,0,8,5,4]
# count = 0
# new_arr = []
# for i in range(0,len(arr)):
#     for j in range(0,len(arr)):
#         if arr[i] == arr[j]:
#             count = count + 1    
#     if count == 1:
#         new_arr.append(arr[i])
#         count = 0
#     else:
#         count = 0
# print(new_arr)       


# #__________________
# arr1 = []
# for i in range(0,len(arr)):
#     if arr[i] not in arr1:
#         arr1.append(arr[i])

# print(arr1)        



#revere an array
# lis  = [1,2,3,4,5,6,6,8]
# lis2 = []
# for i in range(len(lis)-1,-1,-1):
#     lis2.append(lis[i])
# print(lis2)    


# lis = [1,2,3,4,5,6,6,8]
# left = 0
# right = len(lis)-1
# while left < right:
    
#     lis[left]  =  lis[left] + lis[right]
#     lis[right] =  lis[left] - lis[right] 
#     lis[left]  =  lis[left] - lis[right]
#     left  = left + 1 
#     right = right - 1
      
# print(lis)
# def rotate(nums, k):
#     for i in range(0,k):
#         last = nums.pop()
#         nums.insert[0, last]
#     print(nums)

# rotate([1,2,3,4,5,6,7],3)   
nums = [1,2,3,4,5,6,7]
k = 3

for i in range(k):
    last = nums.pop()   # last element nikal lo
    nums.insert(0, last)  # starting me daal do

print(nums)     