outstanding = 0
excellent = 0
average = 0
fail = 0

for scholarship in range(10):
    Recipiant = int(input("What is your score:"))
    if Recipiant >= 90:
        print("Oustanding")
        outstanding = outstanding + 1
    elif Recipiant >=80:
        print("Excellent")
        excellent = excellent + 1
    elif Recipiant >=50:
        print("Average")
        average = average + 1
    else:
        print('fail')
        fail = fail + 1

print("GRADE SUMMARY")
print("OUTSTANDING:",outstanding)
print("EXCELLENT:",excellent)
print("AVERAGE:",average)
print("FAIL",fail)