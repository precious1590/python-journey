    
def get_student_details():
    name = input("ENTER NAME: ")
    age = int(input("AGE: "))
    waec = int(input("WAEC SCORE: "))
    return name, age, waec


def calculate_waec(waec):
    if waec >= 90:
        return "Outstanding"
    elif waec >= 80:
        return "EXCELLENT"
    elif waec >= 45:
        return "Eligible"
    else:
        return "Denied"


def print_report(name, age, waec, grade):
    print("\n========== FINAL REPORT ==========")
    print("Name:", name)
    print("Age:", age)
    print("WAEC Score:", waec)
    print("Grade:", grade)
    print("==================================")


# ---------- Main Program ----------

# Step 1: Collect the student's details
name, age, waec = get_student_details()

# Step 2: Calculate the student's grade
grade = calculate_waec(waec)

# Step 3: Print the final report
print_report(name, age, waec, grade)