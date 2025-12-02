import sys
from collections import deque

# -----------------------------
# DATA STRUCTURES
# -----------------------------

students = []  # List of dictionaries
action_queue = deque()  # Queue for action logs


# -----------------------------
# SEARCH (Binary Search by ID)
# -----------------------------

def binary_search(students_sorted, target_id):
    low, high = 0, len(students_sorted) - 1

    while low <= high:
        mid = (low + high) // 2
        if students_sorted[mid]['id'] == target_id:
            return mid
        elif students_sorted[mid]['id'] < target_id:
            low = mid + 1
        else:
            high = mid - 1

    return -1


# -----------------------------
# SORTING (Bubble Sort & Quick Sort)
# -----------------------------

def bubble_sort_by_name(data):
    arr = data.copy()
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j]['name'] > arr[j + 1]['name']:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def quick_sort_by_grade(data):
    if len(data) <= 1:
        return data
    pivot = data[0]
    lesser = [x for x in data[1:] if x['grade'] < pivot['grade']]
    greater = [x for x in data[1:] if x['grade'] >= pivot['grade']]
    return quick_sort_by_grade(lesser) + [pivot] + quick_sort_by_grade(greater)


# -----------------------------
# CRUD OPERATIONS
# -----------------------------

def add_student():
    sid = input("Enter ID: ")
    name = input("Enter name: ")
    grade = float(input("Enter grade: "))

    student = {"id": sid, "name": name, "grade": grade}
    students.append(student)
    action_queue.append(f"Added {name}")
    print("Student added.\n")


def edit_student():
    sid = input("Enter ID to edit: ")

    # Sort by ID to prepare for binary search
    sorted_list = sorted(students, key=lambda x: x['id'])
    idx = binary_search(sorted_list, sid)

    if idx == -1:
        print("Student not found.\n")
        return

    # Get actual student reference
    real_index = students.index(sorted_list[idx])

    print("Leave blank to keep current value:")
    new_name = input(f"New name ({students[real_index]['name']}): ")
    new_grade = input(f"New grade ({students[real_index]['grade']}): ")

    if new_name.strip() != "":
        students[real_index]['name'] = new_name
    if new_grade.strip() != "":
        students[real_index]['grade'] = float(new_grade)

    action_queue.append(f"Edited {sid}")
    print("Student updated.\n")


def delete_student():
    sid = input("Enter ID to delete: ")

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            action_queue.append(f"Deleted {sid}")
            print("Student removed.\n")
            return

    print("Student not found.\n")


# -----------------------------
# DISPLAY
# -----------------------------

def display_sorted():
    print("\nSort by:")
    print("1 - Name (Bubble Sort)")
    print("2 - Grade (Quick Sort)")

    choice = input("Enter choice: ")

    if choice == "1":
        sorted_list = bubble_sort_by_name(students)
    elif choice == "2":
        sorted_list = quick_sort_by_grade(students)
    else:
        print("Invalid choice.\n")
        return

    print("\n--- STUDENT LIST ---")
    for s in sorted_list:
        print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")
    print()


def search_student():
    sid = input("Enter ID to search: ")

    sorted_list = sorted(students, key=lambda x: x['id'])
    idx = binary_search(sorted_list, sid)

    if idx == -1:
        print("Student not found.\n")
        return

    student = sorted_list[idx]
    print("\nStudent Found:")
    print(f"ID: {student['id']}")
    print(f"Name: {student['name']}")
    print(f"Grade: {student['grade']}\n")


# -----------------------------
# MAIN MENU
# -----------------------------

def menu():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1 - Add Student")
        print("2 - Edit Student")
        print("3 - Delete Student")
        print("4 - Display Sorted Students")
        print("5 - Search Student by ID")
        print("6 - View Action Queue")
        print("0 - Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            edit_student()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            display_sorted()
        elif choice == "5":
            search_student()
        elif choice == "6":
            print("\n--- ACTION QUEUE ---")
            for a in action_queue:
                print(a)
            print()
        elif choice == "0":
            print("Goodbye!")
            sys.exit()
        else:
            print("Invalid choice.\n")


menu()
