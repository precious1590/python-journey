#Project 1 – School Registration

for student in range(5):
    Name = input("ENTER NAME:")
    Age = int(input("Age:"))
    Score = int(input("WAEC score:"))

    if Score >= 90 :
        print("     FINAL REPORT     ")
        print("NAME:",Name)
        print("AGE:",Age)
        print ("WAEC SCORE:",Score)
        print("Outstanding Result!!!!")
    elif Score >=80 :
         print("     FINAL REPORT     ")
         print("NAME:",Name)
         print("AGE:",Age)
         print ("WAEC SCORE:",Score)
         print("Excellent Result!!!!")
    elif Score >=45 :
         print("     FINAL REPORT     ")
         print("NAME:",Name)
         print("AGE:",Age)
         print ("WAEC SCORE:",Score)
         print("Eligible")
    else:
          print("     FINAL REPORT     ")
          print("NAME:",Name)
          print("AGE:",Age)
          print ("WAEC SCORE:",Score)
          print("Denied")

