"""
Sem Exam: Python Essentials - Files, APIs and JSON
Student: Y.AMARNATH REDDY
Run in a Jupyter Notebook cell.
"""
import csv
import json
from pathlib import Path

# Jupyter has no __file__, so use the notebook's current working directory
DATA_DIR = Path.cwd()
CSV_FILE = DATA_DIR / "students.csv"
SAMPLE_JSON_FILE = DATA_DIR / "supplementary.json"
OUTPUT_FILE = DATA_DIR / "combined_results.json"

# ---------- Create the student CSV with the required names ----------
with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "python", "maths", "english"])
    writer.writerow(["John", 85, 90, 80])
    writer.writerow(["Abhi", 72, 68, 75])
    writer.writerow(["Amar", 60, 55, 70])

# ---------- Create the supplementary JSON if it is missing ----------
if not SAMPLE_JSON_FILE.exists():
    sample_data = {
        "college": "Sample College",
        "session": "Sem Exam",
        "notes": "Supplementary data for the sem exam"
    }
    with SAMPLE_JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump(sample_data, file, indent=4)


def calculate_grade(total):
    if total >= 270:
        return "A"
    elif total >= 240:
        return "B"
    elif total >= 210:
        return "C"
    else:
        return "D"


def read_student_records():
    students = []
    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            marks = [int(row["python"]), int(row["maths"]), int(row["english"])]
            total = sum(marks)
            students.append({
                "name": row["name"],
                "marks": marks,
                "total": total,
                "grade": calculate_grade(total)
            })
    return students


def read_supplementary_data():
    # A sample JSON file is used so the practical works without internet access.
    with SAMPLE_JSON_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    students = read_student_records()
    extra_data = read_supplementary_data()

    result = {
        "prepared_by": "Y.AMARNATH REDDY",
        "students": students,
        "supplementary_data": extra_data
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("SEM EXAM STUDENT MARKS REPORT - KOUSHIK")
    print("-" * 38)
    for student in students:
        print(f'{student["name"]:<10} Total: {student["total"]:<3} Grade: {student["grade"]}')
    print("-" * 38)
    print(f"Supplementary data loaded: {extra_data['college']}")
    print(f"Saved combined JSON file: {OUTPUT_FILE.name}")


main()
