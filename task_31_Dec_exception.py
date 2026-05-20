class Calculator:
        def __init__(self,first,second,operator):
                self.first_number = first
                self.second_number = second
                self.operator = operator

        def show(self):
                if self.operator == '+':
                        return self.first_number+self.second_number
                
                elif self.operator == '*':
                        return self.first_number * self.second_number
                
                elif self.operator == '-':

                        if self.first_number > self.second_number:
                                return self.first_number-self.second_number
                        
                        elif self.second_number > self.first_number:
                                return self.second_number - self.first_number
                        
                        else:
                                return 0        
                elif self.operator == '/':
                        return self.first_number / self.second_number                 
                else:
                        return "operator is invalid"

try:
        a = int(input("Enter a number"))
        b = int(input("Enter a second number"))  
        operator = input("Enter a operator symbol")
        obj = Calculator(a,b,operator)
        print(obj.show())

except:
        print("Error Invalid formate")