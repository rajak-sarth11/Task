# What are Closures in Python? (Easy + Interview Friendly)
# 📌 Simple definition

# Closure tab banta hai jab:

# ek inner function

# apne outer function ke variables ko yaad rakhta hai

# outer function return ho jane ke baad bhi

# 👉 Matlab: function + uska preserved data = closure
x=11
def outer():
    x = 10      # outer variable

    def inner():
        # nonlocal 
        print(x)
        b = x+1 
        return b  # inner function x ko use kar raha hai

    return inner

func = outer()   # outer execute ho gaya
x = func()          
print(x)
y = func()
print(y) 