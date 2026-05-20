# Q1️⃣ 1 se 10 tak ke numbers ki list banao
# # Expected Output
# [1,2,3,4,5,6,7,8,9,10]
print([i for i in range(0,11)])


# Q2️⃣ 1 se 20 ke even numbers ki list banao
# # Output
# [2,4,6,8,10,12,14,16,18,20]
a =[ i for i in range(10) if i%2 == 0]
print(a)

# Q3️⃣ Given list se har element ka square nikalo
# nums = [1,2,3,4,5]
# # Output
# [1,4,9,16,25]
s = [4,2,5,8,9,5,3]
print([i*i for i in s])

# 4️⃣ String list me se sirf length > 3 wale words lo
# words = ["hi","hello","sun","python","go"]
# # Output
# ["hello","python"]

words = ["hi","hello","sun","python","go"]
print([i for i in words if len(i) > 3])

# Q5️⃣ List se odd numbers ka square banao
# nums = [1,2,3,4,5,6]
# # Output
# [1,9,25]
nums = [1,2,3,4,5,6]
print([i*i for i in nums if i % 2 != 0])

# s = "education"
# # Output
# ['e','u','a','i','o']
s = "education"
print([i for i in s if i in ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']])

# Q7️⃣ Nested list ko flatten karo
# lst = [[1,2],[3,4],[5,6]]
# # Output
# [1,2,3,4,5,6]

lst = [[1,2],[3,4],[5,6]]
k = [j for s in lst for j in s]
print(k)

# l=[]
# a = [[1,2],[2,3],[4,5]]
# for i in a:
#     for j in i:
#         l.append(j)
# print(l)        

# Q8️⃣ 1 se 10 tak numbers ko classify karo
# # Output
# ["odd","even","odd","even","odd","even","odd","even","odd","even"]

k = ["Even" if i % 2 == 0 else "odd" for i in range(0,10)]
print(k)

# Q9️⃣ String list ko uppercase me convert karo, lekin sirf jinke andar 'a' ho
# words = ["apple","dog","cat","ball"]
# # Output
# ["APPLE","CAT","BALL"]
words = ["apple","dog","cat","ball"]
k = [i.upper() for i in words if 'a' in i]
print(k)

# Q🔟 Dictionary se sirf values ki list banao jinki value > 50 ho
# marks = {"A":40,"B":70,"C":90,"D":30}
# # Output
# [70,90]
marks = {"A":40,"B":70,"C":90,"D":30}
k = [marks[i] for i in marks if marks[i] > 50 ]
print(k)
a= {1,23,3,4,5,3,2}
print(a.add(4))
print(a)



#++++++++++++++++++++++++=new+++++++++++++++++++++++++++++
# 1️⃣ Find Common Elements Between Two Lists
# a = [1, 2, 3, 4, 5]
# b = [3, 4, 5, 6, 7]
# # Output: [3, 4, 5]
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]
j = [i  for i in a if i in b] 
print(j)

# 3️⃣ Remove Duplicate Elements Using Comprehension
# nums = [1, 2, 2, 3, 4, 4, 5]
# # Output: [1, 2, 3, 4, 5]
nums = [1, 2, 2, 3, 4, 4, 5]
new = [nums[0]]+[nums[i] for i in range(1,len(nums)) if nums[i-1] != nums[i]]
print(new)


# nums = [1, 2, 3, 4, 5]
# # Output: {2: 8, 4: 64}

nums = [1, 2, 3, 4, 5]
k = { k : k*k*k for k in nums if k % 2 == 0} 
print(k)


# 5️⃣ Extract Numbers Divisible by Both 3 and 5
# nums = list(range(1, 51))
# # Output: [15, 30, 45]

new = {i for i in range(0,51) if i%3 ==0 or i%5 == 0}
print(new)