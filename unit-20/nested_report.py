countries = {
    "Nigeria": {
        "capital": "Abuja",
        "developers": 85000,
        "students": 420
    },
    "Kenya": {
        "capital": "Nairobi",
        "developers": 62000,
        "students": 385
    },
    "Ghana": {
        "capital": "Accra",
        "developers": 41000,
        "students": 310
    }
}

total_developers = 0

print("=" * 65)
print("AFRICAN TECHNOLOGY REPORT")
print("=" * 65)

for country, data in countries.items():
    print(f"{country:<10} | Capital: {data['capital']:<8} | Developers: {data['developers']:,} | Students: {data['students']}")

    total_developers += data["developers"]

print("=" * 65)
print(f"Total countries: {len(countries)}")
print(f"Total developers: {total_developers:,}")
print("=" * 65)
