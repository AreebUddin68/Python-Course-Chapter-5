# Dictinoary 
marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78
}
# print(marks, type(marks))

# Dictionary methods
# marks.update({"Alice": 88})
# print(marks.keys())
# print(marks.values())
# print(marks.items())

# Sets
a = {1, 5 ,32}
b = {1, 2, 5, 32}
e = () # this is empty s
a.add(2)
print(a)  # Output: {1, 2, 5, 32}

# Operation on sets

# len(a)  # Length of the s
# a.remove(5)
# print(a)  # Output: {1, 2, 32}
# a.pop()
# print(a)  # Output: {1, 2}
# print(a.union(b))  # Output: {1, 2, 5, 32}
# print(a.intersection(b))  # Output: {1, 32}

# Question 1
Meaning = {
    "Chalna" : "To walk",
    "Dorna" : "To run",
    "Uthna" : "To get up"
}
# word = input("Enter a word in Urdu: ")
# print(Meaning.get(word, "Word not found"))

# Question 2
# s = set()
# n1 = int(input("Enter first number: "))
# s.add(n1)
# n1 = int(input("Enter second number: "))
# s.add(n1)
# n1 = int(input("Enter third number: "))
# s.add(n1)
# n1 = int(input("Enter fourth number: "))
# s.add(n1)
# n1 = int(input("Enter fifth number: "))
# s.add(n1)
# n1 = int(input("Enter sixth number: "))
# s.add(n1)
# n1 = int(input("Enter seventh number: "))
# s.add(n1)
# n1 = int(input("Enter eighth number: "))
# s.add(n1)
# print(s)

# Question 3
# s = set()
# s.add(1)
# s.add("2")
# print(s)  # Output: {1, '2'}

# Question 4
# s = set()
# s.add(20)
# s.add(20.0)
# s.add("20")
# print(s)  # Output: {20, '20'}

# Question 5
# d = {}
# name = input("Enter your name: ")
# language = input("Enter your favorite programming language: ")
# d.update({name: language})
# name = input("Enter your name: ")
# language = input("Enter your favorite programming language: ")
# d.update({name: language})
# name = input("Enter your name: ")
# language = input("Enter your favorite programming language: ")
# d.update({name: language})
# name = input("Enter your name: ")
# language = input("Enter your favorite programming language: ")
# d.update({name: language})
# print(d)  # Output: {'name1': 'language1', 'name2': 'language2', ...}



