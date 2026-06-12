names = []
ages = []
grads = []
department = []

def add_student():
    while True:
        name = input("Enter The Name :=> OR Enter done to ended The program :  ")

        if name == "done":
            break

        names.append(name)
        try:
           age = int(input("Enter The Age : "))
           
           ages.append(age)
        except ValueError:
      
          print(" Error : Wrong value Please Try agine 🔄️") 
          continue  
        grad = float(input("Enter The Grade : "))
        grads.append(grad)

        depart = input("Enter The Department : ")
        department.append(depart)
    print("\nStudents Data:\n")
    for i in range(len(names)):
        print(
        f"Name: {names[i]} | "
        f"Age: {ages[i]} | "
        f"Grade: {grads[i]} | "
        f"Department: {department[i]}"
        )
  
add_student()


