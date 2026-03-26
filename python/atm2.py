import json

data = {
    "1001" : {"pin": "1234","balance" : 10000.0},
    "1002" : {"pin":"1221","balance"  : 50000.0}
}
try:
    with open("balance.json","r")as f:
        accounts = json.load(f)
except :
    with open("balance.json","w")as f:          #if your file does not exist with your data it will creat a new file 
        json.dump(data,f)
    with open("balance.json","r")as f:          #this will append the above data in that created file 
        accounts = json.load(f)
        
def verify_account():               # To check the account is exists or not 
    acc_id = input("Enter the id : ")
    if acc_id in accounts :
        pin = input("\nEnter the pin : ")
        if pin == accounts[acc_id]["pin"]:
            print("\n login successful \n")
            return acc_id
        else:
            print("wrong pin pleas try again \n")   
    else:
        print("SORRY ! your id is not found \n") 
        
        new_acc()       
        return None

def new_acc():              #if account does not exist it will creat one with 0.0 balance
    with open("balance.json","r")as f:
        new_data = json.load(f)

    atm_id = input("\nenter the new id = ")
    new_pin = input("\nenter new pin = ")
    new_data[atm_id] = {"pin": new_pin,"balance":0.0}

    with open("balance.json","w")as f:
        json.dump(new_data,f)

    print("\n your account added successfully\n")

def check_bal(acc_id):
    try:
        
        print(f"Your balance is {accounts[acc_id]["balance"]}")
    except :
        
        print("No balance file found ,reseting to 0")

def withdraw_money(acc_id):  #to withdraw the money 

        amt = int(input("entr the amount = "))
        if amt <= 0 :
            print("enter the valid amount\n")
        elif amt >accounts[acc_id]["balance"]:
            print("You dont have that much money \n")
        elif amt < accounts[acc_id]["balance"] and amt >0 :    
            accounts[acc_id]["balance"] -= amt
            print(f"The amount {amt} is debited from your account \nAvailable Balance = {accounts[acc_id]["balance"]}")
            with open("balance.json","w")as f:         #this will add new data to your account
                json.dump(accounts,f)
        else :
            print("invalid amount \n") 

def deposite_money(acc_id): # this function is for adding the money in your account
        try :

            deposite = int(input("enter the amount = "))    
            if deposite >0:
                accounts[acc_id]["balance"] += deposite
                print(f"\nThe amount {deposite} is added is your account \n total amount = {accounts[acc_id]["balance"]}")
                with open("balance.json","w")as f:
                    json.dump(accounts,f)        # this  will replace old data with new
            else :
                print("enter a valid amount\n")   
        except ValueError:
            print("errrrorr")
def exite():
    print("\nThank you for visiting us\n")
    
acc_id = verify_account()
# -----------main program ----------
if acc_id:
    while True: 
        print("\n------ATM menu-------\n")
        print("1.check the balance\n")
        print("2.withdraw money\n")
        print("3.Deposite money\n")
        print("4.Exit\n")

        choise = int(input("enter a choise (1-4): "))

        if choise == 1 :
            check_bal(acc_id)
        elif choise == 2 :
            withdraw_money(acc_id)
        elif choise == 3:
            deposite_money(acc_id)
        elif choise == 4 :
            exite() 
            break
        else:
            print(" Invalid input \n Enter from above menu")
else:
     print(" login again for using our services \n")    