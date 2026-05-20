a = 10
print("Memory address of a:", id(a))

b = 10
print("Memory address of b:", id(b))  # Might be same as a due to small integer caching

a = 30
print("Memory address of a now:", id(a))