#1
a = int(input("შეიყვანეთ პირველი კათეტის სიგრძე(მთელი დადებითი რიცხვი) : "))
b = int(input("შეიყვანეთ მეორე კათეტის სიგრძე(მთელი დადებითი რიცხვი) : "))
c = (a**2 + b**2) ** 0.5
s = a * b / 2
print(f"ჰიპოტენუზა: {c}")
print(f"ფართობი: {s}")

#2
total_seconds = int(input("შეიყვანეთ წამების რაოდენობა(მთელი დადებითი რიცხვი) : "))
hours = total_seconds // 3600
minutes = total_seconds % 3600 // 60
seconds = total_seconds % 60

print(f"{total_seconds} წამი არის {hours} საათი, {minutes} წუთი და {seconds} წამი")



