score = -1

while score < 0 or score > 100:
    score = float(input("Enter your exam score (0 to 100): "))

    if score < 0 or score > 100:
        print("Invalid score. Please enter a value between 0 and 100.")

print(f"Valid score recorded: {score}")
