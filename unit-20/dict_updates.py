developer = {
    "name": "Dhikrullah Sulaiman",
    "country": "Nigeria",
    "specialisation": "Software Engineering",
    "experience": 1
}

print(f"Original dictionary: {developer}")

developer["city"] = "Osogbo"
developer["language"] = "Python"

print(f"After adding new keys: {developer}")

developer["experience"] = 2

print(f"After updating experience: {developer}")

removed_value = developer.pop("city")

print(f"Removed city: {removed_value}")
print(f"After removing city: {developer}")

if "language" in developer:
    print(f"Programming language: {developer['language']}")
else:
    print("Programming language not found")
