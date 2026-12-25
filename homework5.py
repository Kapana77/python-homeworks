#1
n = int(input("enter number: "))

result = 1

for i in range(1, n + 1):
    result *= i

print(result)

#2
for i in range(1,10):
    for j in range(1, 10):
        prod = i * j
        print(f"{i} * {j} = {prod}")
    print(".........")

#3
to_pay = 50

while to_pay > 0:
    print(f"გადასახდელი თანხა: {to_pay} ლარი")
    payed = int(input("მოათავსეთ კუპიურა (5,10,20): "))
    while payed not in (5, 10, 20):
        payed = int(input("არავალიდური კუპიურა, შეიტანეთ ვალიდური კუპიურა (5,10,20): "))
    to_pay -= payed

print(f"ხურდა: {-to_pay} ლარი")
