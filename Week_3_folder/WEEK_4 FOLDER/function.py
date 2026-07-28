def final_report(name, age, score, status):
    print("\n----- FINAL REPORT -----")
    print("NAME:", name)
    print("AGE:", age)
    print("WAEC SCORE:", score)
    print("STATUS:", status)


for student in range(5):

    name = input("ENTER NAME: ")
    age = int(input("Age: "))
    score = int(input("WAEC Score: "))

    if score >= 90:
        final_report(name, age, score, "Outstanding")

    elif score >= 80:
        final_report(name, age, score, "Excellent")

    elif score >= 45:
        final_report(name, age, score, "Eligible")

    else:
        final_report(name, age, score, "Denied")