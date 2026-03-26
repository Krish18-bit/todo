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