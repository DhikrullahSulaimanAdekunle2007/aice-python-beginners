countries = []

print(f"Empty list: {countries}")

countries.append("Nigeria")
print(f"After first append: {countries}")

countries.append("Ghana")
print(f"After second append: {countries}")

countries.append("Kenya")
print(f"After third append: {countries}")

countries.append("Rwanda")
print(f"After fourth append: {countries}")

countries.insert(1, "Senegal")
print(f"After insert: {countries}")

removed_country = countries.pop()
print(f"Removed item: {removed_country}")

print(f"Final list: {countries}")
