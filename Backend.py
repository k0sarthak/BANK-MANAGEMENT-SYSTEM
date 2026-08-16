# BANK MANAGEMENT SYSTEM
# # 1 Create a bank account
# 2 Deposit money
# 3 Withdraw money
# 4 Update account information
# 5 Delete account
# Admin login secret code to access whole database

import json
import random
import string
from pathlib import Path


class Bank:
    database = 'data.json'
    data = []
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.load(fs)
        else:
            print("No such file exists!")
    except Exception as err:
        print(f"An exception occurred as {err}")
    @staticmethod
    def update():
        with open(Bank.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))
    @classmethod
    def __accountgenerate(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%^&*()", k=3)
        id = alpha + num + spchar
        random.shuffle(id)
        return ''.join(id)

    def createaccount(self):
        info ={
            "name": input("Enter your name:"),
            "age": int(input("Enter your age:")),
            "email": input("Enter your email:"),
            "pin": int(input("Enter your 4 digit PIN:")),
            "accountNo.": Bank.__accountgenerate(),
            "balance": 0
        }
        if info["age"] < 18 or len(str(info["pin"])) != 4:
            print("You are not eligible to create an account.")
        else:
            print("Account created successfully!")
            for i in info:
                print(f"{i}: {info[i]}")
            print("Please remember your account number and PIN for future transactions.")
            Bank.data.append(info)
            Bank.update()
    def depositmoney(self):
        accnumber = input("Enter your account number:")
        pin = int(input("Enter your 4 digit PIN:"))
        userdata = [i for i in Bank.data if i["accountNo."] == accnumber and i["pin"] == pin]
        if not userdata:
            print("Invalid account number or PIN.")
        else:
            amount = int(input("Enter the amount to deposit:"))
            if amount <=0 or amount > 100000:
                print("Invalid amount. Please enter a valid amount and below 100000.") 
            else:
                userdata[0]['balance'] += amount
                Bank.update()
                print(f"Amount deposited successfully! Your new balance is: {userdata[0]['balance']}")
    def withdrawmoney(self):
        accnumber = input("Enter your account number:")
        pin = int(input("Enter your 4 digit PIN:"))
        userdata = [i for i in Bank.data if i["accountNo."] == accnumber and i["pin"] == pin]
        if not userdata:
            print("Invalid account number or PIN.")
        else:
            amount = int(input("Enter the amount to withdraw:"))
            if amount <= 0 or amount > userdata[0]["balance"]:
                print("Invalid amount. Please enter a valid amount and below your balance.")
            else:
                userdata[0]["balance"] -= amount
                Bank.update()
                print(f"Amount withdrawn successfully! Your new balance is: {userdata[0]['balance']}")
    def updateaccount(self):
        accnumber = input("Enter your account number:")
        pin = int(input("Enter your 4 digit PIN:"))
        userdata = [i for i in Bank.data if i["accountNo."] == accnumber and i["pin"] == pin]
        if not userdata:
            print("Invalid account number or PIN.")
        else:
            print("What information do you want to update?")
            print("Press 1 for name.")
            print("Press 2 for email.")
            print("Press 3 for PIN.")
            choice = int(input("Enter your choice:"))
            if choice == 1:
                newname = input("Enter your new name:")
                userdata[0]["name"] = newname
                Bank.update()
                print("Name updated successfully!")
            elif choice == 2:
                newemail = input("Enter your new email:")
                userdata[0]["email"] = newemail
                Bank.update()
                print("Email updated successfully!")
            elif choice == 3:
                print("Confirm your identity by entering your current PIN.")
                currentpin = int(input("Enter your current 4-digit PIN:"))
                if currentpin != userdata[0]["pin"]:
                    print("Invalid PIN. Please try again.")
                else:
                    print("Enter Confirm to change your PIN.")
                    confirm = input("Enter Confirm:")
                    if confirm == "Confirm":
                        newpin = int(input("Enter your new 4-digit PIN:"))
                        userdata[0]["pin"] = newpin
                        Bank.update()
                        print("PIN updated successfully!")
                    else:
                        print("Update cancelled.")
    def deleteaccount(self):
        accnumber = input("Enter your account number:")
        pin = int(input("Enter your 4 digit PIN:"))
        userdata = [i for i in Bank.data if i["accountNo."] == accnumber and i["pin"] == pin]
        if not userdata:
            print("Invalid account number or PIN.")
        else:
            print("Are you sure you want to delete your account? This action cannot be undone.")
            confirm = input("Enter Confirm to delete your account:")
            if confirm == "Confirm":
                Bank.data.remove(userdata[0])
                Bank.update()
                print("Account deleted successfully!")
            else:
                print("Account deletion cancelled.")


user = Bank()
print("Press 1 for creating a bank account.")
print("Press 2 for depositing money.")
print("Press 3 for withdrawing money.")
print("Press 4 for updating account information.")
print("Press 5 for deleting an account.")
choice = int(input("Enter your choice:"))
if choice == 1:
    user.createaccount()
if choice == 2:
    user.depositmoney()
if choice == 3:
    user.withdrawmoney()
if choice == 4:
    user.updateaccount()
if choice == 5:
    user.deleteaccount()
if choice == 4379:
    print("Admin login detected!")
    code = int(input("Enter passcode:"))
    if code == 111101:
        print("Access granted!")
        print("Here is the whole database:")
        print(Bank.data)
    else:
        print("Login failed!")
else:
    print("Invalid choice. Please try again.")
    continue_choice = input("Do you want to continue? (yes/no):")
if continue_choice.lower() == "yes":
    # Restart the program
    exec(open(__file__).read())

