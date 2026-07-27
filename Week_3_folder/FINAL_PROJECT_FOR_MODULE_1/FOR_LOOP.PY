count = 0
for Attenndance in range(5):
    Attendee = input("Name:")
    if  not Attendee:
        print("Enter your name")
    else:
        print("welcome")
        count = count+1

print("TOTAL ATTENDANCE =",count)
