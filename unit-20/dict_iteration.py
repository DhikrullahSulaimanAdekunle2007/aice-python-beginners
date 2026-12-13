student = {
    "name": "Dhikrullah Sulaiman",
    "age": 19,
    "country": "Nigeria",
    "university": "Osun State University",
    "department": "Software Engineering"
}

print("=" * 45)
print("STUDENT PROFILE")
print("=" * 45)

for key, value in student.items():
    print(f"{key.title():<15}: {value}")

print("=" * 45)
