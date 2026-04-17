FILE_NAME='student.txt'

def add_student():
    roll=int(input("Enter roll no:"))
    name=input("Enter name:") 
    age=int(input("Enter age:")) 
    course=input("Enter course:") 

    with open(FILE_NAME,'a') as file:
        file.write(f"{roll},{name},{age},{course}\n")
    print("Data entered successfully")

def view_students():
    try:
        with open(FILE_NAME,'r') as file:
            print("Student record")
            for line in file:
                data=line.strip().split(",")
                # Added check to prevent index errors if line is empty
                if len(data) == 4:
                    print("Roll number",data[0],"Name:",data[1],"Age:",data[2],"Course:",data[3])
                    print()

    except FileNotFoundError:
        print("File not found")

while True:
    print("Menu")
    print("1.Add new student")
    print("2.View Students")
    print("3.Exit")
    choice=int(input("Enter your choice : "))

    if choice == 1:
        add_student()
    elif choice==2:
        view_students()
    elif choice == 3:
        break
    else:
        print("Invalid choice")