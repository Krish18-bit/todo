pin_code = 1234

pin = int(input("enter your new pin code = "))


def check_bal():
    try:
        with open("balance.txt","r") as f:
            content = f.read().strip()
            bal = float(content)
            print(f"Your balance is {bal}")
    except :
        with open("balance.txt","w") as f:
            f.write("0.0")
        print("No balance file found ,reseting to 0")

def withdraw_money():

    with open("balance.txt","r") as f:
        content = f.read().strip()
        bal = float(content)

        amt = int(input("entr the amount = "))
        if amt <= 0 :
            print("enter the valid amount\n")
        elif amt >bal:
            print("You dont have that much money \n")
        elif amt<bal and amt >0 :    
            bal = bal - amt
            with open("balance.txt","w") as f:
                f.write(str(bal))
            print(f"The amount {amt} is credited from your account \nAvailable Balance = {bal}")
        else :
            print("invalid amount \n") 


def deposite_money():
        try :
            with open("balance.txt","r") as f:
                content = f.read().strip()
                bal = float(content)
                deposite = int(input("enter the amount = "))    
                if deposite >0:
                    bal = bal + deposite
                
                    with open("balance.txt","w") as f:
                        f.write(str(bal))
                    print(f"The amount {deposite} is added is your account \n total amount = {bal}")
                else :
                  print("enter a valid amount\n")   
        except ValueError:
            print("errrro")
def exite():
    print("Thank you for visiting us ")
    

if pin_code == pin:
    print("Your pin is correct \n")
    print("------ATM menu-------\n")
    print("1.check the balance\n")
    print("2.withdraw money\n")
    print("3.Deposite money\n")
    print("4.Exit\n")

    choise = int(input("enter a choise (1-4): "))

    
    if choise == 1 :
        check_bal()
    elif choise == 2 :
        withdraw_money()
    elif choise == 3:
        deposite_money()
    elif choise == 4 :
        exite()

    
else:
    print("YOu have entered a wrong pin\n")


