import os
from datetime import datetime

FILE_NAME = "student_records.txt"


def get_student_details():
    """Step 2 & Step 6: Accept student details and generate current timestamp."""
    name = input("Enter Student Name : ").strip()
    roll_no = input("Enter Roll Number  : ").strip()
    course = input("Enter Course Name  : ").strip()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Roll No: {roll_no} | Name: {name} | Course: {course} | Added On: {timestamp}\n"


def create_and_write_record():
    """Step 1 & Step 3: Create student_records.txt using Write Mode ('w')."""
    print("\n--- Create File & Write New Record (Write Mode 'w') ---")
    record = get_student_details()
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        file.write("=== STUDENT RECORD MANAGEMENT SYSTEM ===\n")
        file.write(record)
    print(f"[SUCCESS] File '{FILE_NAME}' created and initial record saved (Write Mode).")


def append_student_record():
    """Step 5 & Step 6: Add new student record without overwriting (Append Mode 'a')."""
    print("\n--- Add New Student Record (Append Mode 'a') ---")
    record = get_student_details()
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(record)
    print(f"[SUCCESS] New student record appended to '{FILE_NAME}' (Append Mode).")


def display_all_records():
    """Step 4: Read and display all stored records using Read Mode ('r')."""
    print("\n--- Stored Student Records (Read Mode 'r') ---")
    if not os.path.exists(FILE_NAME):
        print(f"[WARNING] '{FILE_NAME}' does not exist yet. Use Option 1 first.")
        return
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        print(file.read())


def check_file_status():
    """Step 7: Use os module to check file existence and display file size."""
    print("\n--- File Verification Using os Module ---")
    if os.path.exists(FILE_NAME):
        size_bytes = os.path.getsize(FILE_NAME)
        print(f"[EXISTS] File Found : {FILE_NAME}")
        print(f"[SIZE]   File Size  : {size_bytes} bytes ({size_bytes / 1024:.2f} KB)")
    else:
        print(f"[NOT FOUND] File '{FILE_NAME}' does not exist.")


def main():
    while True:
        print("\n==========================================")
        print("   STUDENT RECORD MANAGEMENT SYSTEM")
        print("==========================================")
        print("1. Create File & Store Record (Write Mode 'w')")
        print("2. Add New Student Record     (Append Mode 'a')")
        print("3. Display All Records        (Read Mode 'r')")
        print("4. Check File Exists & Size   (os Module)")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            create_and_write_record()
        elif choice == "2":
            append_student_record()
        elif choice == "3":
            display_all_records()
        elif choice == "4":
            check_file_status()
        elif choice == "5":
            print("Exiting Student Record Management System. Goodbye!")
            break
        else:
            print("[ERROR] Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()