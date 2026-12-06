"""Functions and file handling for student records."""
import csv
import json
from pathlib import Path
DATA_DIR=Path(__file__).parent / "data"
CSV_FILE=DATA_DIR / "students.csv"
JSON_FILE=DATA_DIR / "students.json"

class StudentManager:
    def __init__(self):
        DATA_DIR.mkdir(exist_ok=True)
        if not CSV_FILE.exists():
            with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
                writer=csv.DictWriter(file, fieldnames=["name", "roll_no", "course"])
                writer.writeheader()
    def _read_students(self):
        try:
            with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except FileNotFoundError:
            return []
    def _write_students(self, students):
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer=csv.DictWriter(file, fieldnames=["name", "roll_no", "course"])
            writer.writeheader()
            writer.writerows(students)
    def add_student(self, name, roll_no, course):
        if not all([name, roll_no, course]):
            raise ValueError("All fields are required.")
        students=self._read_students()
        if any(student["roll_no"] == roll_no for student in students):
            print("A student with this roll number already exists.")
            return
        students.append({"name": name, "roll_no": roll_no, "course": course})
        self._write_students(students)
        print("Student added successfully.")
    def view_students(self):
        students = self._read_students()
        if not students:
            print("No student records found.")
            return
        # List comprehension example: prepare readable student summaries.
        summaries=[
            f'Name: {s["name"]} | Roll No: {s["roll_no"]} | Course: {s["course"]}'
            for s in students
        ]
        for summary in summaries:
            print(summary)

    def search_student(self, roll_no):
        students=self._read_students()
        matches=list(filter(lambda student: student["roll_no"] == roll_no, students))
        if matches:
            print(matches[0])
        else:
            print("Student not found.")
    def update_student(self, roll_no, new_name, new_course):
        students=self._read_students()
        for student in students:
            if student["roll_no"]==roll_no:
                if new_name:
                    student["name"]=new_name
                if new_course:
                    student["course"]=new_course
                self._write_students(students)
                print("Student updated successfully.")
                return
        print("Student not found.")
    def delete_student(self, roll_no):
        students=self._read_students()
        updated_students=[s for s in students if s["roll_no"] != roll_no]
        if len(updated_students)==len(students):
            print("Student not found.")
            return
        self._write_students(updated_students)
        print("Student deleted successfully.")
    def export_to_json(self):
        students=self._read_students()
        with JSON_FILE.open("w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        print(f"Records exported to {JSON_FILE}.")
