class OverdraftError(Exception):
    pass
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            print("Enter a valid amount")
        else:
            self.__balance += amount
            print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.__balance:
            raise OverdraftError("Insufficient balance!")

        self.__balance -= amount
        print("Withdrawn:", amount)

account = BankAccount(1000)

print("Balance:", account.balance)
account.deposit(500)
account.withdraw(200)
try:
    account.withdraw(2000)
except OverdraftError as error:
    print(error)
print("Final balance:", account.balance)
