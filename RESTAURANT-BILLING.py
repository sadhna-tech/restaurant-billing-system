menu = {
    "Burger": 120,
    "Pizza": 250,
    "Pasta": 180,
    "Cold Drink": 50
}

total_bill = 0

print("===== MENU =====")

for item, price in menu.items():
    print(f"{item}: Rs.{price}")

while True:
    item = input("\nEnter item name (or 'done' to finish): ")

    if item.lower() == "done":
        break

    if item in menu:
        total_bill += menu[item]
        print(f"{item} added to your order.")
    else:
        print("Item not available.")

print("\n===== BILL =====")
print("Total Amount: Rs.", total_bill)
print("Thank you for visiting!")