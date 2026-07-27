AMOUNT =  30

while AMOUNT >0:
    User = int(input("how much are you withdrawing:"))
    if User > AMOUNT:
        print("Amount is not Availible current balance",AMOUNT)
    elif User <= AMOUNT:
        print("Withdraw")
        AMOUNT = AMOUNT -User
print("NO money in the ATM")
