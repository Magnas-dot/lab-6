##3. Define a class BankAccount with private attributes account_number and
##balance. Implement methods to deposit and withdraw money, ensuring that
##the balance cannot go below zero. Provide a method to get the account
##details. Test the class by performing deposit and withdrawal operations.

class BankAccount:
    def __init__(self,account_number,balance):
        self.__account_number=account_number
        self.__balance=balance

    def deposit(self):
        try:
            amt=float(input("Enter the amount you want to deposit: "))
            self.__balance+=amt
            print(f"Rs.{amt} is successfuly deposited into your account")
        except Exception as e:
            print("some error occured while depositing amount.Try again later")


    def withdraw(self):
        try:
            amt=float(input("Enter the amount you want to withdraw: "))
            if self.__balance>=amt:
                print(f"Rs.{amt} successfully withdrawn from your account")
                self.__balance-=amt
            elif amt<0:
                print("Please enter a valid amount to withdraw")

            else:
                print("Sorry you dont have that amount of money in your account")
        except Exception as e:
            print("some error occoured while withdrawing.Please try again later")

    def account_details(self):
        print("----Account Details----")
        print(f"Account_number:{self.__account_number}")
        print(f"Balance:{self.__balance}")
 
a1=BankAccount(587349587,0)
a1.deposit()
a1.withdraw()
a1.account_details()



                
        
