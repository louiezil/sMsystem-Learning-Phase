from students import (
    menu,
    add_student,
    add_grades,
    view,
    update,
    delete,
    average,
    total_average,
)
from database import load_data, save_data

data = load_data()

while True:
    choice = menu()
    if choice == 1:
        student_added = add_student(data, save_data)
    elif choice == 2:
        added_grades = add_grades(data, save_data)
    elif choice == 3:
        view_data = view(data)
    elif choice == 4:
        updated = update(data, save_data)
    elif choice == 5:
        deleted = delete(data, save_data)
    elif choice == 6:
        averaged = average(data)
    elif choice == 7:
        total_averaged = total_average(data)
    elif choice == 8:
        print("exit sucess...")
        break
