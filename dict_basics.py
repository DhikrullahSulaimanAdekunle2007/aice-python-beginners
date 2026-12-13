student = {
    "name": "Dhikrullah Sulaiman",
    "age": 19,
    "country": "Nigeria",
    "university": "Osun State University",
    "department": "Software Engineering"
}

print(f"Student dictionary: {student}")

print(f"Name: {student['name']}")
print(f"Country: {student['country']}")
print(f"Department: {student['department']}")

print(f"GPA: {student.get('gpa', 'Not set')}")
