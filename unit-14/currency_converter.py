NGN_TO_USD = 0.00063
NGN_TO_KES = 0.082

amount = float(input("Enter amount in Naira (NGN): "))

usd = amount * NGN_TO_USD
kes = amount * NGN_TO_KES

print(f"NGN {amount:,.2f} is equal to:")
print(f"USD ${usd:,.2f}")
print(f"KES {kes:,.2f}")
