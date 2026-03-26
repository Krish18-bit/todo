accounts = {   
     "1001" : {"pin": "1234","balance" : 10000.0,"acc_type": 1},
    "1002" : {"pin":"1221","balance" : 50000.0,"acc_type": 2}
}   
acc_id = "1001"
print(f"Your balance is {accounts[acc_id]['balance']}")
