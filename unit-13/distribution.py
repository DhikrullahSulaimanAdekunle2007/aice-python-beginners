total_books = 125
total_groups = 6

complete_shares = total_books // total_groups
leftovers = total_books % total_groups

print(f"Total books: {total_books}")
print(f"Total groups: {total_groups}")
print(f"Books per group: {complete_shares}")
print(f"Leftover books: {leftovers}")

if total_books % 2 == 0:
    print(f"{total_books} is an even number.")
else:
    print(f"{total_books} is an odd number.")
