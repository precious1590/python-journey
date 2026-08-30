words = ["mango", "apple", "mango", "banana", "apple", "mango"]
#Build a dictionary that counts how many times each word appears
#Expected result: {"mango": 3, "apple": 2, "banana": 1}
#(Hint: loop through words, use .get() to check/increment counts)

words = ["mango", "apple", "mango", "banana", "apple", "mango"]
counts = {}

for word in words:
    if word in counts:
        counts[word] = counts[word] + 1
    else:
        counts[word] = 1

print(counts)