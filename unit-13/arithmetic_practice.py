income = 150000
expenses = 45000
price = 2500
quantity = 8
total_students = 125
students_per_group = 6
principal = 100000
rate = 0.08
years = 2

print(f"Addition: {income + expenses}")
print(f"Subtraction: {income - expenses}")
print(f"Multiplication: {price * quantity}")
print(f"Division: {income / quantity}")
print(f"Floor division: {total_students // students_per_group}")
print(f"Modulo: {total_students % students_per_group}")
print(f"Exponentiation: {principal * (1 + rate) ** years:.2f}")
