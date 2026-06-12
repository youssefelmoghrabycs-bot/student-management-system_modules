names = []
ages = []
grads = []
department = []


def delete_Student():
    delt = input("Enter The name you want to delete : ")

    if len(names) == 0:
        print("You didn’t Enter any data")
    else:
        if delt in names:
            index = names.index(delt)

            names.pop(index)
            ages.pop(index)
            grads.pop(index)
            department.pop(index)

            print("Student deleted successfully")
        else:
            print("Student not found")




