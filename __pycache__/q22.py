class BankAccount:
    def __init__(self, name, account_number):
        self.__name = name
        self.__account_number = account_number


    @property
    def name(self):
        return self.__name


    @name.setter
    def name(self, new_name):
        self.__name = new_name


    @property
    def account_number(self):
        return self.__account_number


    @account_number.setter
    def account_number(self, new_account_number):
        self.__account_number = new_account_number


account =BankAccount("Arun","1234567890")
print("name:",account.name)
print("Account Number:",account.account_number)
