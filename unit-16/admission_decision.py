name = input("Enter your full name: ").strip().title()
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA (0.0-4.0): "))
has_laptop = input("Do you own a laptop? (yes/no): ").strip().lower()

age_eligible = age >= 16
gpa_eligible = gpa >= 2.0
has_device = has_laptop == "yes"

if not age_eligible:
    decision = "DECLINED"
    reason = "Applicant must be at least 16 years old."
elif not gpa_eligible:
    decision = "DECLINED"
    reason = "Minimum GPA of 2.0 required."
elif gpa >= 3.5 and age_eligible:
    decision = "ADMITTED - SCHOLARSHIP TRACK"
    reason = "Exceptional academic record."
elif gpa >= 2.5 and has_device:
    decision = "ADMITTED - STANDARD TRACK"
    reason = "Meets all standard entry requirements."
else:
    decision = "WAITLISTED"
    reason = "Further review required."

laptop_status = "Available" if has_device else "Unavailable"

print("=" * 40)
print("AiCE SMART ADMISSION PORTAL")
print("=" * 40)
print(f"Applicant: {name}")
print(f"Age: {age}")
print(f"GPA: {gpa:.2f}")
print(f"Laptop: {laptop_status}")
print(f"Decision: {decision}")
print(f"Reason: {reason}")
print("=" * 40)
