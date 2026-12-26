my_list = []

for i in range(5):
    num = int(input("Enter an integer: "))
    my_list.append(num)

def changeme():
    my_list[4] = 87

changeme()

print(my_list)