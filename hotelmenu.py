menu = {
    'pizza': 40,
    'pasta': 50,
    'burger': 60,
    'salad': 70,
    'cofee': 80
}

print("welcome to python restaurant")
print("pizza: RS40\npasta: RS50\nburger: RS60\nsalad: RS70\ncofee: RS80")

order_total = 0

item_1 = input("enter the name of item you want to order=")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to your order")
else:
    print(f"ordered item {item_1} is not available yet!")

another_order = input("do you want to add another item? (yes/no)")

# ❌ Pehle aapne 'if' nahi lagaya tha, wahan 'if' lagana zaroori hai:
if another_order == "yes":
    item_2 = input("enter the name of second item=")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order")
    else:
        print(f"ordered item {item_2} is not available!")

print(f"The total amount of items to pay is {order_total}")