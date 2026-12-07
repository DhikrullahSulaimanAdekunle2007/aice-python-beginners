scores = [78, 85, 92, 35, 48, 67, 88, 74, 95]

total = 0
passed = 0
failed = 0

for score in scores:
    total += score

    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 40:
        grade = "D"
    else:
        grade = "F"

    if score >= 50:
        passed += 1
    else:
        failed += 1

    print(f"Score: {score} | Grade: {grade}")

average = total / len(scores)

print("=" * 40)
print("STUDENT PERFORMANCE ANALYSER")
print("=" * 40)
print(f"Total students: {len(scores)}")
print(f"Passed students: {passed}")
print(f"Failed students: {failed}")
print(f"Average score: {average:.2f}")
print("=" * 40`)
