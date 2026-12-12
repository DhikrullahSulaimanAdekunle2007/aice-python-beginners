countries = ["Nigeria", "Ghana", "Kenya", "Senegal", "Rwanda", "Egypt"]

print(f"Countries: {countries}")

print(f"Is Nigeria in the list? {'Nigeria' in countries}")
print(f"Is Canada in the list? {'Canada' in countries}")

position = countries.index("Kenya")

print(f"Kenya is at index: {position}")
print(f"Kenya is at position: {position + 1}")
