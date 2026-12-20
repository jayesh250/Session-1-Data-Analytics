my_list = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter a number: "))
    my_list.append(num)

even_list = []
odd_list = []

for i in my_list:
    if i % 2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)

print("Original List:", my_list)
print("Even Number List:", even_list)
print("Odd Number List:", odd_list)