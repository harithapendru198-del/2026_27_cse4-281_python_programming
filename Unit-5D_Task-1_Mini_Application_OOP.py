class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  # kept private

    def deposit(self, amount):
        self.__balance = self.__balance + amount
        print(self.name, "deposited", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance = self.__balance - amount
            print(self.name, "withdrew", amount)
        else:
            print("Insufficient balance")

    def check_balance(self):
        print(self.name, "balance:", self.__balance)

    
    def get_balance(self):
        return self.__balance



class SavingsAccount(BankAccount):
    
    def calculate_interest(self):
        interest = self.get_balance() * 0.05  
        print("Interest:", interest)
        return interest



savi = SavingsAccount("Ravi", 6000)
savi.deposit(1000)         
savi.calculate_interest()  
savi.check_balance()       
