name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA (0.0-4.0): "))

print("=" * 40)
print("STUDENT REGISTRATION SUMMARY")
print("=" * 40)

print(f"Full name: {name}")
print(f"Country: {country}")
print(f"Age: {age}")
print(f"GPA: {gpa:.2f} / 4.0")

print("=" * 40)
print(f"Welcome to AiCE, {name}!")
