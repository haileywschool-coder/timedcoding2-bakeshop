# GOALS:
#   - Prints to screen the menu
#   - Prompt user for item they wish to order
#   - Asks user how many of that item they wish to order
#       - Continues to prompt user for item choice and quantity
#       - until they type "DONE"
#   - Calculates total based on subtotal of items ordered with sales tax
#   - Prints to screen amount due
#  BONUS GOALS:
#   - Confirms to user rsult of reciept
#       - How many of what, at what base price
#   - Handles unexpected user input

# Price variables in case price changes
MUFFIN = 5.95
KING_CAKE = 4.95
CROISSANT = 3.95
SCONE = 3.75

# Initialize variables, constants, and lists
menu_price = [MUFFIN, KING_CAKE, CROISSANT, SCONE]
subtotal = 0
SALES_TAX = 0.0945

# Prints menu
print("Boudreaux & Thibodeaux's Bakery")
print("------------------------------------")
print("1. Muffin: $" + str(menu_price[0]))
print("2. King Cake Slice: $" + str(menu_price[1]))
print("3. Croissant: $" + str(menu_price[2]))
print("4. Scone: $" + str(menu_price[3]))
print("------------------------------------")

# Asks for order and stores value in uppercase
print("What would you like to order?")
order = input("Type the appropriate number of the menu item: ")
order = order.upper()

# Main while loop for if the user is still ordering
while order != "DONE":
    # Inner while loop for if the input is invalid
    while order != "1" and order != "2" and order != "3" and order != "4" and order != "DONE":
        print("I'm sorry. That is not an appropriate response.")
        print()
        order = input("Type the appropriate number of the menu item or DONE to end: ")
        order = order.upper()
    #checks if "done" was entered
    if order == "DONE":
        break
    # Turns string into int
    order_number = int(order)
    # Checks what the user ordered
    if order_number == 1:
        item_index = 0
        item_name = "muffin"
    elif order_number == 2:
        item_index = 1
        item_name = "king cake slice"
    elif order_number == 3:
        item_index = 2
        item_name = "croissant"
    else:
        item_index = 3
        item_name = "scone"
    # grabs that item's price
    item_price = menu_price[item_index]
    # asks for quantity
    order_quantity = int(input("How many of that item would you like to order? "))
    print("You have ordered " + str(order_quantity) + " " + item_name + "(s) for $" + str(item_price) + " each.")
    # find this order part's price and add to subtotal
    for i in range(order_quantity):
        subtotal += item_price
    # FOR FUN/BONUS- Show subtotal as loop progresses
    print("Your current subtotal is ${:.2f}".format(subtotal))
    print()
    # Orders again
    print("What would you like to order?")
    order = input("Type the appropriate number of the menu item or DONE when order is complete: ")

# Calculate the total
total = subtotal + (subtotal * SALES_TAX)

print()
print("------------------------")
print("Your total is ${:.2f}".format(total))
