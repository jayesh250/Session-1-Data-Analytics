amount = int(input("Enter the amount: "))

if amount < 1000:
    discount = amount * 5 / 100
elif amount < 2000:
    discount = amount * 10 / 100
elif amount < 4500:
    discount = amount * 15 / 100
else:
    discount = amount * 20 / 100

print("Discount amount:", discount)
print("Final amount:", amount - discount)