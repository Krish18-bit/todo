import json
accounts = {   
     "1001" : {"pin": "1234","balance" : 10000.0,"acc_type": 1},
    "1002" : {"pin":"1221","balance"  : 50000.0,"acc_type": 2}
}    

try:
    with open("balance.json","r")as f:
        accounts = json.load(f)
except :
    with open("balance.json","w")as f:        
        json.dump(accounts,f)
    with open("balance.json","r")as f:          
        accounts = json.load(f)

print("-------welcome to ATM-------")
print("\nchoose your language \n")
print("1.Marathi \t2.English \n3.Hindi \t4.other language ")
k = input("Enter the language no. = ")
if k != "2":
    print("\nSORRRY  for truble we dont have other than ENGLISH language \n")
            
def verify_account():   
    i =3
    acc_id = input("\nEnter the ATM id : ")
    if acc_id in accounts :
        print("\nyou have only 3 attempts to enter the pin ")
        while (i>=1):
            pin = input("\nEnter the pin : ")
            if pin == accounts[acc_id]["pin"]:
                print("\nchoose the account type - \n1.Saving account\n2.Current account \n3.Fixed deposit account\n")

                acc_type = int(input("Enter the account type : "))
                if acc_type == accounts[acc_id]["acc_type"]:
                    print("\n login successful \n")
                    return acc_id
                    break
                else:
                    print("Your account type does not correct \n ")
                    break
            else:
                print("wrong pin ! please try again \n")
                print(f"you only {i-1} attempts left\n") 
                i -= 1

    else:
        print("SORRY ! your id is not found \n")         
        new_acc()

def new_acc():              
    with open("balance.json","r")as f:
        new_data = json.load(f)

    atm_id = input("\nenter the new id = ")
    new_pin = input("\nenter new pin = ")
    print("\nchoose the account type - \n1.Saving account\n2.Current account \n3.Fixed deposit account\n")
    acc_typ = int(input("\nEnter the account type = "))
    
    new_data[atm_id] = {"pin": new_pin,"balance":0.0,"acc_type": acc_typ}

    with open("balance.json","w")as f:
        json.dump(new_data,f)
    print("\n your account added successfully\n")

def save_acc_data():
    with open("balance.json","w")as f:
        json.dump(accounts,f,indent=4)

def check_bal(acc_id):
    print(f"Your balance is {accounts[acc_id]['balance']}")

def withdraw_money(acc_id):   
        print("\n-- withdraw menu --\n")
        print("1.1000\n2.5000\n3.10000\n4.other amount\n")
        n = int(input("Enter option : "))
        if accounts[acc_id]["balance"] == 0.0 :
            print("\nsorry ! your balance is 0.0 ")
        else:
            if n == 1:
                accounts[acc_id]["balance"] -= 1000
                print(f"The amount Rs.{1000} debited from your account \nAvailable Balance = {accounts[acc_id]['balance']}")
            elif n== 2:
                accounts[acc_id]["balance"] -= 5000
                print(f"The amount Rs.{5000} debited from your account \nAvailable Balance = {accounts[acc_id]['balance']}")
            elif n==3:
                accounts[acc_id]["balance"] -= 10000
                print(f"The amount Rs.{10000} debited from your account \nAvailable Balance = {accounts[acc_id]['balance']}")
            elif n== 4:
                amt = int(input("entr the amount = "))
                if amt <= 0 :
                    print("enter the valid amount\n")
                elif amt >accounts[acc_id]["balance"]:
                    print("You dont have that much money \n")
                elif amt < accounts[acc_id]["balance"] and amt >0 :    
                    accounts[acc_id]["balance"] -= amt
                    print(f"\nThe amount Rs.{amt} is debited from your account \nAvailable Balance = {accounts[acc_id]['balance']}")
                    print("\n Please Collect Your Cash $$ ")
                    save_acc_data()
                else :
                    print("invalid amount \n")

def deposite_money(acc_id): 
        
        deposite = int(input("enter the amount = "))    
        if deposite >0:
            accounts[acc_id]["balance"] += deposite
            print(f"\nThe amount {deposite} is added is your account \nAvailable amount = {accounts[acc_id]['balance']}")
            save_acc_data()
        else :
            print("enter a valid amount\n")   
        4
def exite():
    print("\n Do you want reciet \n1.yes \t\t2.no")
    r = int(input("choose the option : "))
    if r == 1:
        print(f"\nAccount id = {acc_id}")
        print(f"Available Balance = {accounts[acc_id]['balance']}")
        print("\nThank you for visiting us\n")
    elif r ==2:   
        print("\nThank you for visiting us\n")
    else: 
        print("\nInvalid input  \n")

acc_id = verify_account()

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
     print("Come again for using our services \n")    