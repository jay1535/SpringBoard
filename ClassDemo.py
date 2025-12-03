
# 1. Encapsulation + Abstraction


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          
        self.__balance = balance    

    def deposit(self, amount):
        """Public method - user interacts without knowing inner details (abstraction)."""
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        """Abstraction + encapsulation: private balance controlled safely."""
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")

    def get_balance(self):
        """Getter (encapsulation)."""
        return self.__balance



# 2. Inheritance


class SavingsAccount(BankAccount):
    """Child class that inherits BankAccount."""
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)  
        self.interest_rate = interest_rate

    def add_interest(self):
        """Method specific to child (extra feature)."""
        interest = self.get_balance() * (self.interest_rate / 100)
        self.deposit(interest)



# 3. Polymorphism


class AccountPrinter:
    """Same method name — behaves differently for different account types."""
    def print_details(self, account):
        print(f"Owner: {account.owner}")
        print(f"Balance: ₹{account.get_balance()}")



acc1 = SavingsAccount("Jayant", 1000, 5)

acc1.deposit(500)         # Encapsulation + Abstraction
acc1.withdraw(200)        # Encapsulation
acc1.add_interest()       # Inheritance

printer = AccountPrinter()
printer.print_details(acc1)   # Polymorphism
