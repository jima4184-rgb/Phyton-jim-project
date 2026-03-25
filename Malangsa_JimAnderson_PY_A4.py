while True:
    print("\n===== Student Record Menu =====")
    print("1. Add Record")
    print("2. Show Records")
    print("3. Exit Program")

    option = input("Enter your choice: ")

    if option == "1":
        student_name = input("Student Name: ")

        try:
            student_grade = float(input("Student Grade: "))
        except ValueError:
            print("Invalid input! Grade must be a number.")
            continue

        try:
            with open("students.txt", "a") as f:
                f.write(f"{student_name},{student_grade}\n")
            print("Record added successfully!")
        except:
            print("Error: Unable to save record.")

    elif option == "2":
        try:
            with open("students.txt", "r") as f:
                data = f.readlines()

                if len(data) == 0:
                    print("No records available.")
                else:
                    print("\n===== Student Records =====")
                    for item in data:
                        name, grade = item.strip().split(",")
                        print(f"{name} - {grade}")

        except FileNotFoundError:
            print("No records available.")

    elif option == "3":
        print("Program terminated. Thank you!")
        break

    else:
        print("Invalid option. Please choose between 1-3.")