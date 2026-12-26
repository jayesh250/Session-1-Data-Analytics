my_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

def update_list():
    global my_list
    my_list[5] = 70

update_list()

print(my_list)