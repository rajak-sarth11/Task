# try:
#         a = int(input("Enter a number"))
#         b = a * a
#         print("Square of number is ", b)

# except:
#         print("Error")   

# else:
#         print("Run successfully")         

# finally:
#         print("Prograned finished")            


 #1.Catching specific error i.e Zero division error
 
try:
        a = 10 / 0 

except ZeroDivisionError :
        print("HI")

except:
        print("Hello") 



#2. Catching multiple exception
try:
        a = 99/00
except (ZeroDivisionError ,NameError) as e:
        print("HI",e)

# except Exception as e:
#         print(e)
# except:
#         print("Hello")      
# 
# 

#3. Catch : All error
# 
try :
        a = i/10

except:
        print("error")   


#4. Exception raise 
# jisme ham exception ke hisab se kam nikalte hai 
#
data = input("Enter a choice 1 for idle, 2 for dosa, 3 for sambar")
print(data)
if data == '1':
        print("Idle is ready")
elif data == '2':
        print("Dosa is ready")
elif data == '3':
        print("Sambar is ready")
else: 
        raise NameError("Apka choice vaild nahe ")  

#5.Custom exception 
class AgeError(Exception):
    pass

def set(age):
    if age < 0:
        raise AgeError("Age cannot be negative.")
    print(f"Age set to {age}")

try:
    set(-5)
except AgeError as e:
    print(e)

# ✔ try + except
# ✔ try + except + else
# ✔ try + except + finally
# ✔ try + except + else + finally
# ✔ try + finally

try:
    a=10/0
finally:
       print("HEllo")