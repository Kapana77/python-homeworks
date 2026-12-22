#1
weight = float(input("შეიყვანეთ წონა(კგ): "))
height = float(input("შეიყვანეთ სიმაღლე(მ): "))

BMI = weight/height**2

if BMI < 19:
    print("underweight")
elif 19 <= BMI <= 25:
    print("normal weight")
else:
    print("overweight")

#2
x = float(input("შეიყვანეთ პირველი რიცხვი: "))
y = float(input("შეიყვანეთ მეორე რიცხვი: "))
op = input("შეიყვანეთ არითმეტიკული ოპერატორი (+, -, /, *): ")

if op == "+":
    print(x + y)
elif op == "-":
    print(x - y)
elif op == "/":
    if y == 0:
        print("ნულზე გაყოფა შეუძლებელია")
    else:
        print(x / y)
elif op == "*":
    print(x * y)
else:
    print("unsupported operator")

#3
a = int(input("შეიყვანეთ პირველი რიცხვი a: "))
b = int(input("შეიყვანეთ მეორე რიცხვი b: "))
c = int(input("შეიყვანეთ მესამე რიცხვი c: "))

while a == b or a == c or b == c:
    if a == b:
        a = int(input("რიცხვები a და b ერთმანეთს არ უნდა ემთხვეოდეს a: "))
        b = int(input("რიცხვები a და b ერთმანეთს არ უნდა ემთხვეოდეს b: "))
    elif a == c:
        a = int(input("რიცხვები a და c ერთმანეთს არ უნდა ემთხვეოდეს a: "))
        c = int(input("რიცხვები a და c ერთმანეთს არ უნდა ემთხვეოდეს c: "))
    else:
        b = int(input("რიცხვები b და c ერთმანეთს არ უნდა ემთხვეოდეს b: "))
        c = int(input("რიცხვები b და c ერთმანეთს არ უნდა ემთხვეოდეს c: "))

max_num = a

if b > max_num:
    max_num = b
if c > max_num:
    max_num = c

print(f"ყველაზე დიდი რიცხვია: {max_num}")