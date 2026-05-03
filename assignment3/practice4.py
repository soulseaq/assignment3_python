import os
import csv
import json

print("Checking file...")
if not os.path.exists("students.csv"):
    print("Error: students.csv not found. Please download the file from LMS.")
    exit()
print("File found: students.csv")

print("Checking output folder...")
if not os.path.exists("output"):
    os.makedirs("output")
    print("Output folder created: output/")
else:
    print("Output folder already exists: output/")

with open("students.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    students = list(reader)

print(f"Total students: {len(students)}")
print("First 5 rows:")
print("-" * 30)
for row in students[:5]:
    print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")
print("-" * 30)

top10 = sorted(students, key=lambda x: float(x["final_exam_score"]), reverse=True)[:10]

print("-" * 30)
print("Top 10 Students by Exam Score")
print("-" * 30)
for i in range(len(top10)):
    s = top10[i]
    print(f"{i+1}. {s['student_id']} | {s['country']} | {s['major']} | Score: {float(s['final_exam_score'])} | GPA: {float(s['GPA'])}")
print("-" * 30)

result = {
    "analysis": "Top 10 Students by Exam Score",
    "total_students": len(students),
    "top_10": [
        {
            "rank": i + 1,
            "student_id": top10[i]["student_id"],
            "country": top10[i]["country"],
            "major": top10[i]["major"],
            "final_exam_score": float(top10[i]["final_exam_score"]),
            "GPA": float(top10[i]["GPA"])
        }
        for i in range(len(top10))
    ]
}

with open("output/result.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=4)

print("=" * 30)
print("ANALYSIS RESULT")
print("=" * 30)
print(f"Analysis      : Top 10 Students by Exam Score")
print(f"Total students: {len(students)}")
print("Top 10 saved to output/result.json")
print("=" * 30)
print("Result saved to output/result.json")
