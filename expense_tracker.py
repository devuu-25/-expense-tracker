# EXPENSE TRACKER
# DecodeLabs Project 2
# Name:DEVIKA P K

print("="*35)
print("     EXPENSE TRACKER")
print("="*35)
print("Enter your expenses one by one.")
print("Type '0' to exit and see your total.")
print("="*35)

total = 0
expense_count = 0

while True:
    user_input = input("Enter expense amount: ")
    
    if user_input == "0":
        break
    
    expense = float(user_input)
    total = total + expense
    expense_count = expense_count + 1
    print(f"✓ Added ₹{expense}. Running total: ₹{total}")

print("\n" + "="*35)
print("     EXPENSE SUMMARY")
print("="*35)
print(f"Total expenses: {expense_count}")
print(f"Total amount spent: ₹{total}")
print("="*35)
print("Goodbye!")