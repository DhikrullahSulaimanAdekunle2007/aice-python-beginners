students = [
    {"name": "Dhikrullah", "score": 85},
    {"name": "Amara", "score": 78},
    {"name": "Kofi", "score": 92},
    {"name": "Fatima", "score": 67},
    {"name": "Ngozi", "score": 95}
]

total = 0

for student in students:
    total += student["score"]
    print(f"Name: {student['name']} | Score: {student['score']}")

average = total / len(students)

sorted_students = sorted(students, key=lambda student: student["name"])

print("=" * 40)
print("COHORT ANALYSIS")
print("=" * 40)
print(f"Total students: {len(students)}")
print(f"Total score: {total}")
    print(f"Average score: {average:.2f}")

    print("\nSorted student names:")

    for student in sorted_students:
        print(student["name"])
