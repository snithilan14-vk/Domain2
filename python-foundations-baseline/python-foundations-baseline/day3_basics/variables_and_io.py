# Day 3: Variables, Data Types, and Input/Output

name = input("Enter your name: ")
age = int(input("Enter your age: "))
study_hours = float(input("Hours spent studying Python today: "))
is_committed = True

print("\n--- Profile Summary ---")
print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Study Hours: {study_hours} (type: {type(study_hours).__name__})")
print(f"Committed to 5-day plan: {is_committed} (type: {type(is_committed).__name__})")

# Basic calculation
projected_monthly_hours = study_hours * 30
print(f"\nAt this pace, you will study {projected_monthly_hours:.1f} hours in 30 days.")
