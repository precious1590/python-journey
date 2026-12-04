student ={
    "name":"Kappy",
    "age":26,
    "fav_language": "PIDGIN",
    "learning_python":True
}
print(student["age"])
print(student["fav_language"])
print(student["learning_python"])

student["email"] = "kappy@gmail.com"

del student["fav_language"]
print(student)

if "name" in student:
    print("has name")

for key, value in student.items():
    print(key, "->", value)

for key in student:          # loops over keys only
    print(key)

for value in student.values():  # loops over values only
    print(value)

school = {
    "student1": {"name": "Chidi", "score": 85},
    "student2": {"name": "Amaka", "score": 90}
}

print(school["student1"]["name"])
print(school["student2"]["name"])


car = {"brand": "Toyota", "year": 2018}
car["color"] = "black"
for key, value in car.items():
    print (key,":", value)
print(car.get("model", "unknown"))
# 1. Add a key "color" = "black"
# 2. Print all key-value pairs using a loop
# 3. Try car["model"] using .get() with a default of "Unknown"
   
book = {"title": "Things Fall Apart",
        "author": "Achebe",
        "pages": 209}

#Change pages to 215
#Add a new key "year" = 1958
#Delete the "author" key
#Print the final dictionary

book["pages"] = 215
del book["author"]
print(book)



