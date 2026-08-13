import random

# Generate random student names and subjects
student_names = [
    "Siva",
    "Anjali",
    "Rohan",
    "Priya",
    "Vikram",
    "Meena",
    "Kiran",
    "Harini",
    "Rahul",
    "Deepa",
]

subject_names = [
    "Math",
    "Physics",
    "Chemistry",
    "Biology",
    "English",
    "History",
    "Geography",
    "Computer",
    "Art",
    "Sports",
]

num_students = 5
num_subjects = 5

students = []
for i in range(num_students):
    name = random.choice(student_names)
    subjects = random.sample(subject_names, num_subjects)
    marks = {subject: random.randint(0, 99) for subject in subjects}
    total_marks = sum(marks.values())
    average_marks = total_marks / num_subjects

    students.append(
        {
            "name": name,
            "subjects": marks,
            "total": total_marks,
            "average": average_marks,
        }
    )

# Find topper by highest average
topper = max(students, key=lambda student: student["average"])

print("Student Marks Manager Report")
print("----------------------------")
for student in students:
    print(f"Name: {student['name']}")
    for subject, mark in student["subjects"].items():
        print(f"  {subject}: {mark}")
    print(f"  Total: {student['total']}")
    print(f"  Average: {student['average']:.2f}")
    print()

print("Topper")
print("-------")
print(f"Name: {topper['name']}")
print(f"Average Marks: {topper['average']:.2f}")
print("Congratulations!")
