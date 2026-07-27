
Attempt = 3

while Attempt > 0:
    Password = int(input("Enter Password:"))
    if Password !="1234":
        print("try again!!")
        Attempt = Attempt - 1
         
    else:
        print("WELCOME!!!")
        break
if Attempt == 0:
    print("card blocked!!!")
 
 



