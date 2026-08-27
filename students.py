# lets create our menu in a function


def menu():
    while True:
        print("\n" + "=" * 40)
        print("1.add student")
        print("2.add grades")
        print("3.view")
        print("4.update student")
        print("5.delete student")
        print("6.Find the average of a student")
        print("7.find the total average of the students")
        print("8.exit")
        print("\n" + "=" * 40)
        try:
            choice = int(input("Enter a preferred Option 1-8: "))
            if 1 <= choice <= 8:
                return choice
        except ValueError:
            print("Enter only digits")


def check_student_unavailable(data):
    if not data:
        print("no data found in data")
    for attempts in range(3):
        name = input("enter student Name: ").strip()
        if not name:
            print("empty input not allowed...try again")
            continue
        if name in data:
            print(f"student '{name}' already exist")
        else:
            return name
    print("attempts to get available name failed")
    return None


def get_valid_age():
    for attempts in range(3):
        try:
            age = int(input("Enter Student Age: "))
            if 18 <= age <= 45:
                return age
            print("invalid age limit ...try again")
        except ValueError:
            print("only digits allowed ...try again")
    return None


def add_student(data, save):
    # check available name
    name = check_student_unavailable(data)
    if name is not None:
        age = get_valid_age()
        if age is not None:
            data[name] = {"Age": age, "Grades": []}
            save(data)
            print("\n student '{name}' saved success")

            print("\n" + "=" * 40)
            print(f"Name: {name}")
            print(f"Age: {data[name]['Age']}")
            print(f"Grades: {data[name]['Grades']}")
            print("=" * 40)
        else:
            print("student registration failed...")
            return False
    else:
        print("student registration failed...")
        return False


def check_name_availability(data):
    if not data:
        print("data is empty...")
        return None
    for attempts in range(3):
        name = input("Enter name of student: ")
        if not name:
            print("name cant be empty...try again")
            continue
        if name in data:
            print("\n" + "=" * 40)
            print("DATA OF SELCTED STUDENT")
            print("=" * 40)
            print(f"Name: {name}")
            print(f"Age: {data[name]['Age']}")
            print(f"Grades: {data[name]['Grades']}")
            print("=" * 40)
            return name
        else:
            print("student not found in data...try again")
    return None


def add_grades(data, save):
    # now lets find and update the grades
    name = check_name_availability(data)
    if name is None:
        print("failed finding a student...")
        return False
    grades = data[name]["Grades"]

    if grades:
        print(f" student '{name}' already has  existing grades")
        print("Update is preferable")
        return False
    added_grades = []
    while len(added_grades) < 3:
        try:
            grade = int(input("Enter grade 0-100: "))
            if 0 <= grade <= 100:
                added_grades.append(grade)
            else:
                print("invalid grade limit...try again")
        except ValueError:
            print("input error ...try again")
    if added_grades and len(added_grades) == 3:
        data[name]["Grades"] = added_grades
        save(data)
        print("\n" + "=" * 40)
        print("STUDENT WITH ADDED GRADES")
        print("=" * 40)
        print(f"Name: {name}")
        print(f"Age: {data[name]['Age']}")
        print(f"Grades: {data[name]['Grades']}")
        print("=" * 40)
        return True


def view(data):
    if not data:
        print("no student in data")
        return False

    # first we ask if the user wants to view all students
    print("\n" + "=" * 40)
    print("Choose the prefered option")
    print("=" * 40)
    print("\n1.view a student")
    print("2.view existing students")
    print("3.exit/cancel")

    # we tak ethe choice and give the result
    for attempts in range(3):
        option = input("Enter prefered option: ").strip()
        if not option:
            print("option can't be empty...try again")
            continue
        # check and display the user
        if option == "1":
            name = check_name_availability(data)
            if name is None:
                print("no student found in data")
                return False

            print("\n" + "=" * 40)
            print("STUDENT DATA")
            print("=" * 40)
            print(f"Name: {name}")
            print(f"Age: {data[name]['Age']}")
            print(f"Grades: {data[name]['Grades']}")
            print("=" * 40)
            return True

        elif option == "2":

            print("\n" + "=" * 40)
            print("EXISTING STUDENTS DATA")
            print("=" * 40)
            for student, info in data.items():
                print(f"Name: {student}")
                print(f"Age: {info['Age']}")
                print(f"Grades: {info['Grades']}")
                print("=" * 40)
            return True
        elif option == "3":
            print("process cancelled...")
            return False
        else:
            print("Invlid input..try again")
    return False


def get_valid_grade():
    for attempts in range(3):
        try:
            age = int(input("Enter a Valid Grade 0-100"))
            if 0 <= age <= 100:
                return age
            else:
                print("invalid age...try again")
        except ValueError:
            print("Digits only allowed...try again")
    return None


def update(data, save):
    # now lets take what the user will input
    ATTEMPTS = 0

    for attempts in range(3):
        # lets ask the user if want to update the age or grade:
        print("\n" + "=" * 40)
        print("CHOOSE THE OPTION BELOW TO UPDATE...")
        print("1.age")
        print("2.grade")
        print("3.exit")
        # now lets take what the user will input
        option = input("ENTER THE OPTION TO UPDATE...: ")
        if not option:
            print("option can't be empty..try again")
            continue

        if option == "1":
            student = check_name_availability(data)
            if student is None:
                print("Age update failed on student verification...")
                return False
            age = get_valid_age()
            if age is None:
                print("Age  verification failed")
                return False
            data[student]["Age"] = age
            save(data)
            print("\n" + "=" * 40)
            print("UPDATED STUDENT DATA")
            print("=" * 40)
            print(f"Name: {student}")
            print(f"Age: {data[student]['Age']}")
            print(f"Grades: {data[student]['Grades']}")
            print("=" * 40)
            return True

        # lets the grades ..firstly each by one
        elif option == "2":
            student = check_name_availability(data)
            if student is None:
                print("Age update failed on student verification...")
                return False

            # get user input
            for attempts in range(3):
                print("\n" + "=" * 40)
                print("SELECT THE OPTION BELOW...")
                print("1.Update a Grade")
                print("2.Update all Grades")
                print("3.Cancel update")
                choice = input("ENTER AN OPTION ABOVE: ")
                if choice == "1":
                    # get the user input
                    for attempts in range(3):
                        print("\n" + "=" * 40)
                        print("1-3 CHOOSE THE SECTION TO UPDATE..DIGITS ONLY !!!")
                        print("1.first Grade")
                        print("2.second Grade")
                        print("3.third grade")

                        try:
                            user_choice = int(input("Enter Section Above: "))
                            if 1 <= user_choice <= 3:
                                grade = get_valid_grade()
                                data[student]["Grades"][user_choice - 1] = grade
                                save(data)
                                print("\n" + "=" * 40)
                                print("UPDATED STUDENT DATA")
                                print("=" * 40)
                                print(f"Name: {student}")
                                print(f"Age: {data[student]['Age']}")
                                print(f"Grades: {data[student]['Grades']}")
                                print("=" * 40)
                                return True
                            else:
                                print("invalid digit input...try again")
                        except ValueError:
                            print("ONly Digits Allowed..try again")
                    print("attempts on Grade selection failed")
                    return False
                elif choice == "2":
                    grades = []
                    print("\n" + "=" * 40)
                    print("SELECTED STUDENT DATA")
                    print("=" * 40)
                    print(f"Name: {student}")
                    print(f"Age: {data[student]['Age']}")
                    print(f"Grades: {data[student]['Grades']}")
                    print("=" * 40)

                    # get all grades into grades and save
                    while len(grades) < 3:
                        try:
                            grade = int(input("Enter Grade: "))
                            if 0 <= grade <= 100:
                                grades.append(grade)
                            else:
                                print("invalid grade...0-100...try again")
                        except ValueError:
                            print("Only Digits allowed")
                    data[student]["Grades"] = grades
                    save(data)
                    print("\n" + "=" * 40)
                    print("UPDATED STUDENT DATA")
                    print("=" * 40)
                    print(f"Name: {student}")
                    print(f"Age: {data[student]['Age']}")
                    print(f"Grades: {data[student]['Grades']}")
                    print("=" * 40)
                    return True
                elif choice == "3":
                    print("update aborted success")
                    return False
                else:
                    print("invalid choice ...try again")
        elif option == "3":
            print("update Cancelled success")
            return False
        else:
            print("invalid Option ...try again")
    print("Update error..")
    return False


def delete(data, save):
    name = check_name_availability(data)
    if name is None:
        print("deletion failed on student verification..")
        return False
    # print the student about to be deleted.....
    print("\n" + "=" * 40)
    print("OVERVIEW OF STUDENT TO BE DELETED")
    print("=" * 40)
    print(f"Name: {name}")
    print(f"Age: {data[name]['Age']}")
    print(f"Grades: {data[name]['Grades']}")

    print("\n" + "=" * 40)
    confirm = input("y/n to confirm student data deletion: ")
    if confirm == "y":
        del data[name]
        save(data)
        print("student deletion success")
        return True
    else:
        print("deletion aborted success")
        return False


def average(data):
    student = check_name_availability(data)
    if student is None:
        print("Average calculation failed on student verification")
        return False
    # lets calculated the average and return the avg
    grades = data[student]["Grades"]
    avg = round(sum(grades) / len(grades), 2)
    # we dont have to save to data since we have a function to calculate when ithe grades is anytime updated
    # lets print te update data
    print("\n" + "=" * 40)
    print("OVERVIEW OF STUDENT TO BE DELETED")
    print("=" * 40)
    print(f"Name: {student}")
    print(f"Age: {data[student]['Age']}")
    print(f"Grades: {data[student]['Grades']}")
    print(f"Avg: {avg:.2f}")
    return True


def total_average(data):
    if not data:
        print("Data is empty")
        return False

    grades = []
    for student, info in data.items():
        each_student_grades = info["Grades"]
        grades.extend(each_student_grades)

    avg = round(sum(grades) / len(grades), 2)
    print("\n" + "=" * 40)
    print(f"Total student: {len(data)}")
    print(f"total Grades: {len(grades)}")
    print(f"Avg : {avg:.2f}")

    # bonus point

    for student, info in data.items():
        print("\n" + "=" * 40)
        print(f"Name: {student}")
        print(f"Age: {info['Age']}")
        print(f"Grades: {info['Grades']}")
        print(f"Avg: {sum(info['Grades'])/len(info['Grades']):.2f}")
    return True
