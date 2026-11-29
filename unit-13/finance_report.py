import math

monthly_revenue = [450000, 520000, 610000, 490000, 580000, 700000]

total_revenue = sum(monthly_revenue)
average_revenue = total_revenue / len(monthly_revenue)
highest_revenue = max(monthly_revenue)
lowest_revenue = min(monthly_revenue)
square_root = math.sqrt(total_revenue)

print("FINANCIAL REPORT")
print(f"Total revenue: NGN {total_revenue:,.2f}")
print(f"Average revenue: NGN {average_revenue:,.2f}")
print(f"Highest revenue: NGN {highest_revenue:,}")
print(f"Lowest revenue: NGN {lowest_revenue:,}")
print(f"Square root of total revenue: {square_root:.2f}")
