class Transaction:
    def __init__(self,name,acc_no, balance):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance

    def show(self):
        print("Name   :: ", self.name)
        print("Acc_no :: ",self.acc_no)   
        print("Acc_no :: ",self.balance)    

class account:
    all_account = []
    def __init__(self,name,acc_no,balance):
        self.name = name
        self.acc_no = acc_no
        self.transaction = []
        self.balance = balance

    def add_account(self):
        #self.transaction.append(Transaction(self.name,self.acc_no,self.balance))
        account.all_account.append(Transaction(self.name,self.acc_no,self.balance))
        print("Account Added") 

    # def show(self):
    #      for i in account.all_account:
    #         print(i.name)    

    @classmethod 
    def show_all_account(cls):
        for i in cls.all_account:
            print(i.name)


acc1 = account("Sarth", 101 , 1000)
acc2 = account("Abhay", 102 , 2000)         
acc1.add_account()   
acc2.add_account()  
# acc1.show()
account.show_all_account()
