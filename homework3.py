#1
sentence = "Python is an interesting programming language"

print(len(sentence))
print(sentence[:10])
print(sentence[len(sentence) - 10:])
sentence = sentence.replace("interesting","powerful")
print(sentence.upper())
print(sentence.lower())

#2

name = input("Type name: ")
surname = input("Type surname: ")
age = int(input("Type age: "))
city = input("Type city: ")
favorite_language = input("Type favorite programming language: ")
hobby = input("Type hobby: ")

print("========== MY PROFILE ==========\n")
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")
print("\n================================")