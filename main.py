"""Student Record Management System - Module 02 project."""
from student_manager import StudentManager
def main():
    manager=StudentManager()
    while True:
        print("\n===STUDENT RECORD MANAGEMENT SYSTEM ===")
        print("1.Add student")
        print("2.View all students")
        print("3.Search student")
        print("4.Update student")
        print("5.Delete student")
        print("6.Export records to JSON")
        print("7.Exit")
        try:
            choice=input("Enter your choice (1-7): ").strip()
            if choice=="1":
                name=input("Student name: ").strip()
                roll_no=input("Roll number: ").strip()
                course=input("Course: ").strip()
                manager.add_student(name, roll_no, course)
            elif choice=="2":
                manager.view_students()
            elif choice=="3":
                manager.search_student(input("Enter roll number: ").strip())
            elif choice=="4":
                roll_no=input("Roll number to update: ").strip()
                name=input("New name: ").strip()
                course=input("New course: ").strip()
                manager.update_student(roll_no, name, course)
            elif choice=="5":
                manager.delete_student(input("Roll number to delete: ").strip())
            elif choice=="6":
                manager.export_to_json()
            elif choice=="7":
                print("Thank you for using the system!")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 7.")
        except (ValueError, OSError) as error:
            print(f"Operation failed: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")
        finally:
            print("")
if __name__ == "__main__":
    main()
