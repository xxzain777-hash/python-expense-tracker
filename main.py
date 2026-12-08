# Expense Tracker - My First Python Project
# Made by Yousef Mosad

expenses = []
total = 0

print("=== Welcome to Expense Tracker ===")
print("Write 'stop' to finish")

while True:
    name = input("\nWhat did you buy? : ")
    if name.lower() == "stop":
        break

    try:
        price = float(input("How much? (EGP): "))
    except:
        print("Please write a number only!")
        continue

    expenses.append((name, price))
    total += price
    print(f"Added: {name} - {price} EGP")

print("\n===== Your Report =====")
for item, price in expenses:
    print(f"- {item}: {price} EGP")

print(f"\nTotal spent: {total} EGP")

if total > 500:
    print("You spent a lot today! Try to save.")
else:
    print("Good job! You are saving money.")
