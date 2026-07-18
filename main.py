while True:
    print("\n===== Student Management System =====")
    print("1.Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4.Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input ("Enter your choice: ")
    if choice == "1":
        student_id = input("Enter student id:")
        name = input("Enter Student Name:")
        age = input("Enter Student Age:")
        course = input("Enter student Course:")
        file = open("Students.txt","r")
        data = file.readlines()
        file.close()
        exists =False
        for student in data:
            details = student.strip().split(",")
            if details[0] == student_id:
                exists = True
                break
        if exists:
            print("Students Id Already Exists!")
        else:    
            file = open("Students.txt","a") 
            file.write(student_id + "," + name + "," + age + "," + course + "\n")
            file.close()
            print("Student Added Successfully")
    elif choice == "2":
        file=open("Students.txt","r")
        data = file.readlines()
        file.close()
        if len(data) == 0:
            print("No students Records found")
        else:
            print("\n ----- Student Record -----")
            for student in data:
                details = student.strip().split(",")
                print("------------------")
                print("Id:  ",details[0])
                print("Name:  ",details[1])
                print("Age:  ",details[2])
                print("Course:  ",details[3])
    elif choice == "3":
        search_id = input("enter student id to search")
        file = open("Students.txt","r")
        data = file.readlines()
        file.close()
        found = False
        for student in data:
            details = student.strip().split(",")
            if details[0] == search_id:
                print("\n Student Found")
                print("Id:",details[0])
                print("Name :",details[1])
                print("Age:",details[2])
                print("Course:",details[3])

                found = True
                break
        if found == False:
            print("Student Not found")
    elif choice == "4":
        update_id = input("Enter Student Id to update: ")
        file = open("Students.txt","r")
        data = file.readlines()
        file.close()
        update_data=[]
        found= False
        for student in data:
            details = student.strip().split(",")
            if details[0] == update_id:
                print("Student Found!")
                new_name =input("Enter new name")
                new_age = input("Enter new age")
                new_course = input("Enter new course:")
                update_data.append(update_id + "," + new_name + "," + new_age + "," + new_course + "\n")
                found= True
            else:
                update_data.append(student)
        file = open("Students.txt","w")
        file.writelines(update_data)
        file.close()
        if found:
            print("Student Updated Successfully!")
        else:
            print("Students Not found")        
    elif choice == "5":
        delete_id=input("enter the student id to delete")
        file = open("Students.txt","r")
        data = file.readlines()
        file.close()
        update_data =[]
        found = False
        for student in data:
            details = student.strip().split(",")
            if details[0] == delete_id:
                found = True
            else:   
                update_data.append(student)
        file = open("Students.txt","w")
        file.writelines(update_data)
        file.close()
        if found:
            print("Student Deleted Successfully!")  
        else:
            print("Student not found")          
    elif choice == "6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice ! please try again")                  