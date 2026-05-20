# from abc import ABC, abstractmethod

# class Account(ABC):
#     def __init__(self, account_no, balance):
#         self.account_no = account_no
#         self._balance = balance   # protected

#     def deposit(self, amount):
#         if amount > 0:
#             self._balance += amount
#             print(f"Deposited: {amount}")
#         else:
#             print("Invalid deposit amount")

#     @abstractmethod
#     def withdraw(self, amount):
#         pass

#     def get_balance(self):
#         return self._balance
    
# class SavingsAccount(Account):
#     def __init__(self, account_no, balance, min_balance=500):
#         super().__init__(account_no, balance)
#         self.min_balance = min_balance

#     def withdraw(self, amount):
#         if self._balance - amount >= self.min_balance:
#             self._balance -= amount
#             print(f"Withdrawn: {amount}")
#         else:
#             print("Insufficient balance (min balance rule)")

# class CurrentAccount(Account):
#     def withdraw(self, amount):
#         if amount <= self._balance:
#             self._balance -= amount
#             print(f"Withdrawn: {amount}")
#         else:
#             print("Insufficient balance")

# class Customer:
#     def __init__(self, customer_id, name):
#         self.customer_id = customer_id
#         self.name = name
#         self.accounts = []

#     def add_account(self, account):
#         self.accounts.append(account)

# class Bank:
#     def __init__(self, bank_name):
#         self.bank_name = bank_name
#         self.customers = []

#     def add_customer(self, customer):
#         self.customers.append(customer)

#     def show_customers(self):
#         for c in self.customers:
#             print(f"{c.customer_id} - {c.name}")

# bank = Bank("SBI")

# c1 = Customer(1, "Sarth")

# acc1 = SavingsAccount(101, 5000)
# acc2 = CurrentAccount(102, 3000)

# c1.add_account(acc1)
# c1.add_account(acc2)

# bank.add_customer(c1)

# acc1.deposit(1000)
# acc1.withdraw(2000)
# print("Balance:", acc1.get_balance())                                