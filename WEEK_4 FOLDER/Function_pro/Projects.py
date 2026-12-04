def greet(name):
    print("Hello",name)

greet("Kappy")



def greet(name="Guest"):
    print("Hello",name)

greet()
greet("kappy")



def student(name="kappy", age=26,course="MIT"):
    print(name)
    print(age)
    print(course)

student()

def movie (title,year,rating):
    print(title)
    print(year)
    print(rating)
  

movie("Avatar",year=2009,rating=9)


def multipy(a,b):
    z= a*b
    return(z)

print(multipy(2,28))

#rule  14 is broken, Positional arguments must come before keyword arguments.

def employee(name,department = "IT",salary = 50000):
    print(name)
    print(department)
    print(salary)

employee("kappy")
employee("john",department="Hr")
employee("mary",salary=80000)




