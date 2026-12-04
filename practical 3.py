#menu driven student information system
student={}
def add_student():
    roll=input("Enter Roll No:")
    name=input("Enter Name:")
    dept=input("Enter Department:")
    student[roll]=("Name":name,"Department":dept)
    print("Student added successfully")
def view_student():
    if not student:
        print("No student record found")
        return
    print("\nStudents Record")
    for roll,data in student:
        print("Roll NO:"roll,"| Name:"data[Name],"| Department:"data[Department])
def search_student():
    roll=input("roll no to search:")
    if roll in student:
        print (student[roll])
    else:
        print("Search not found")
def delete_student():
    roll=input("roll no to delete:")
    if roll in student:
        del student[roll]
        print("Student deleted successfully")

while True:
    print("\n 1.Add student")
    print("2.View student")
    print("3.Search student")
    print("4.Delete student")
    print("5.Exit")
          
    choice=int(input("enter choice"))
    if choice==1:
        add_student()
    elif choice==2:
        view_student()
    elif choice==3:
        search_student()
    elif choice==4:
        delete_student()
    elif choice==5;
        print("Exiting")
        break
    else:
        print("choice invalid")




    
