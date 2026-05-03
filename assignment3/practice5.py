import os
import csv
import json


def check_files():
    print("Checking file...")
    if not os.path.exists("students.csv"):
        print("Error: students.csv not found. Please download the file from LMS.")
        return False
    print("File found: students.csv")
    print("Checking output folder...")
    if not os.path.exists("output"):
        os.makedirs("output")
        print("Output folder created: output/")
    else:
        print("Output folder already exists: output/")
    return True


def load_data(filename):
    print("Loading data...")
    try:
        with open(filename, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            students = list(reader)
        print(f"Data loaded successfully: {len(students)} students")
        return students
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Please check the filename.")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []


def preview_data(students, n=5):
    print(f"First {n} rows:")
    print("-" * 30)
    for row in students[:n]:
        print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
    print("-" * 30)


def get_top_students(students, n=10):
    return sorted(students, key=lambda x: float(x["final_exam_score"]), reverse=True)[:n]


if check_files():
    students = load_data("students.csv")
    preview_data(students)

    top10 = get_top_students(students)
    print("-" * 30)
    print("Top 10 Students by Exam Score")
    print("-" * 30)
    for i in range(len(top10)):
        s = top10[i]
        print(f"{i+1}. {s['student_id']} | {s['country']} | {s['major']} | Score: {float(s['final_exam_score'])} | GPA: {float(s['GPA'])}")
    print("-" * 30)

    top5 = get_top_students(students, 5)
    print("-" * 30)
    print("Top 5 Students by Exam Score")
    print("-" * 30)
    for i in range(len(top5)):
        s = top5[i]
        print(f"{i+1}. {s['student_id']} | {s['country']} | {s['major']} | Score: {float(s['final_exam_score'])} | GPA: {float(s['GPA'])}")
    print("-" * 30)

    print("-" * 30)
    print("Lambda / Map / Filter")
    print("-" * 30)
    top_scorers = list(filter(lambda s: float(s["final_exam_score"]) > 95, students))
    print(f"final_exam_score > 95 : {len(top_scorers)}")
    gpa_values = list(map(lambda s: float(s["GPA"]), students))
    print(f"GPA values (first 5)  : {gpa_values[:5]}")
    good_assignments = list(filter(lambda s: float(s["assignment_score"]) > 90, students))
    print(f"assignment_score > 90 : {len(good_assignments)}")
    print("-" * 30)

    load_data("students.csv")
    load_data("wrong_file.csv")