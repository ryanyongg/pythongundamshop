from menus import gundam_menu, cart_options, Membership_list, main_menu_options
from Dictionaries import perfectGrade, realGrade, masterGrade, mechaGirl, motorised, membership
from time import sleep

cart_items = {}


# Used to ask and validate inputs, re-prompts if invalid input is entered.
def option_validation(question, options):
    user_input = input(question)
    while 1:
        if user_input.replace(" ", "").lower() not in options:
            print("Invalid Option")
            user_input = input(question)
            continue
        else:
            user_input = user_input.lower().replace(" ", "")
            user_input = int(user_input)
            return user_input


# Used to select Category and directs to the item selection.
def gundam_shop():
    cat = option_validation('Which category would you like to view?: ', ["1", "2", "3", "4", "5", "6"])
    print("-" * 70)
    if cat == 1:
        add_item(perfectGrade)
    if cat == 2:
        add_item(realGrade)
    if cat == 3:
        add_item(masterGrade)
    if cat == 4:
        add_item(mechaGirl)
    if cat == 5:
        add_item(motorised)
    if cat == 6:
        main_menu_options()


# Used to add an item in the form of a dictionary key,
# with price of item and quantity of item as a list, as the value of the key.
def add_item(category):
    for i in range(len(category)):
        print(f"{i + 1}{'. '}{category[i + 1]['name']:<22}${category[i + 1]['price']}")
    print("-" * 70)
    x = option_validation('Select: ', ["1", "2", "3", "4"])
    while 1:
        try:
            print("-" * 70)
            y = int(input('Enter Quantity: '))
            break
        except ValueError:
            print("Invalid Input")
            continue
    if category[x]['name'] in cart_items:
        cart_items[category[x]['name']][1] += y
    else:
        cart_items[category[x]['name']] = [category[x]['price'], y]
    print("-" * 70)
    print("Item has been added to cart.")
    sleep(1)


# Used to edit the dictionary, either to remove a key entirely or to change the quantity of item.
def edit_cart():
    edit = option_validation("Do you wish to edit the cart?(1 = yes, 2 = no): ", ["1", "2"])
    if edit == 1:
        cart_options()
        option3 = option_validation('Select: ', ["1", "2", "3", "4"])
        while option3 != 4:
            if option3 == 1:
                gundam_menu()
                gundam_shop()
                break
            elif option3 == 2:
                cart_items_list = list(cart_items.keys())
                print("-" * 70)
                for i in range(len(cart_items_list)):
                    print(f"{i + 1}{'. '}{cart_items_list[i]}")
                while 1:
                    try:
                        print("-" * 70)
                        edited_item = int(input("Select item to edit: "))
                        print("-" * 70)

                    except ValueError:
                        print("Invalid Input")
                        continue
                    if edited_item > len(cart_items_list):
                        print("Invalid Input")
                        continue
                    else:
                        break
                while 1:
                    try:
                        edited_quantity = int(input("Enter Quantity: "))
                        break
                    except ValueError:
                        print("Invalid Input")
                        continue
                cart_items[cart_items_list[edited_item - 1]][1] = edited_quantity
                break
            elif option3 == 3:
                cart_items_list = list(cart_items.keys())
                print("-" * 70)
                for i in range(len(cart_items_list)):
                    print(f"{i + 1}{'. '}{cart_items_list[i]}")
                while 1:
                    try:
                        print("-" * 70)
                        removed_item = int(input("Select item to remove: "))
                    except ValueError:
                        print("Invalid Input")
                        continue
                    if removed_item > len(cart_items_list):
                        print("Invalid Input")
                        continue
                    else:
                        break
                del cart_items[cart_items_list[removed_item - 1]]
                break


# Used to view the cart and then later on edit it, or to go to checkout.
def cart_interface():
    print("-" * 70)
    print('Cart Options')
    print("-" * 70)
    print('1. View Cart')
    print('2. Check Out')
    print('3. Exit')
    print("-" * 70)
    option2 = option_validation('Select: ', ["1", "2", "3"])
    while option2 != 3:
        if option2 == 1:
            if len(cart_items) == 0:
                print("-" * 70)
                print("Cart is empty.")
                print("-" * 70)
                sleep(1)
                break
            print("-" * 70)
            print(f'{"Items":<20}{"Item Price":>20}{"Qty":>10}{"Subtotal":>14}')
            print("-" * 70)
            overall_total = 0
            for keys, value in cart_items.items():
                item_price = f'${(cart_items[keys][0])}'
                subtotal_price = f'${cart_items[keys][0] * cart_items[keys][1]:.2f}'
                print(f'{keys:<20}{item_price:>20}{cart_items[keys][1]:>10}{subtotal_price:>14}')
                individual_totals = cart_items[keys][0] * cart_items[keys][1]
                overall_total += individual_totals
                display_total = f'${overall_total:.2f}'
            print(f'\n{"-" * 70}')
            print(f'{"Total price before discount & GST:":<20}{display_total:>30}')
            print("-" * 70)
            edit_cart()
            cart_interface()
            break
        elif option2 == 2:
            if len(cart_items) == 0:
                print("-" * 70)
                print("Cart is empty. Unable to Checkout.")
                print("-" * 70)
                sleep(1)
                break
            print("-" * 70)
            option = option_validation("Do you wish to confirm checkout?(1 = Yes/ 2 = No): ", ["1", "2"])
            if option == 1:
                cart_checkout()
                exit()
            else:
                print("-" * 70)
                print("Checkout Canceled.")
                cart_interface()
                break
        elif option2 == 3:
            break
        else:
            print("Invalid choice.")


# Used to print the receipt and has the calculation of all required values.
def checkout_receipt(member_type, overall_total):
    after_discount = round(overall_total * membership[member_type - 1], 2)
    sub_total = round(after_discount * (108 / 100), 2)
    gst_amount = round(after_discount * (8 / 100), 2)

    max_field_width = max(
        len("Total price before discount & GST:"),
        len("Price after Membership discount:"),
        len("Gst after discount:"),
        len("Total Payable:")
    ) + 5
    overall_total_str = f"${overall_total:.2f}"
    after_discount_str = f"${after_discount:.2f}"
    gst_amount_str = f"${gst_amount:.2f}"
    sub_total_str = f"${sub_total:.2f}"

    print(f'{"Total price before discount & GST:": <{max_field_width}}{overall_total_str: >28}')
    print(f'{"Price after Membership discount:": <{max_field_width}}{after_discount_str: >28}')
    print(f'{"Gst after discount:": <{max_field_width}}{gst_amount_str: >28}')
    print(f'{"Total Payable:": <{max_field_width}}{sub_total_str: >28}')
    print("-" * 70)


# Used to ask for membership, and to display all items that are about to be purchased.
def cart_checkout():
    Membership_list()
    member_type = option_validation("Select membership type: ", ["1", "2", "3", "4"])
    print(f'\n{"-" * 70}')
    print(f'{"Items":<20}{"Item Price":>20}{"Qty":>10}{"Subtotal":>14}')
    print("-" * 70)
    for keys, value in cart_items.items():
        item_price = f'${(cart_items[keys][0])}'
        subtotal_price = f'${cart_items[keys][0] * cart_items[keys][1]:.2f}'
        print(f'{keys:<20}{item_price:>20}{cart_items[keys][1]:>10}{subtotal_price:>14}')
    print(f'\n{"-" * 70}')
    individual_totals = [cart_items[keys][0] * cart_items[keys][1] for keys in cart_items]
    overall_total = sum(individual_totals)
    checkout_receipt(member_type, overall_total)


# Main code that displays all items that can be purchased and leads to all other menus.
def main_menu():
    main_menu_options()
    option = option_validation(f'Select: ', ["1", "2", "3","4"])
    while option != 4:
        if option == 1:
            gundam_menu()
            gundam_shop()
        elif option == 2:
            edit_cart()
        elif option == 3:
            cart_interface()
        main_menu_options()
        option = option_validation("Select: ", ["1", "2", "3","4"])
        continue

main_menu()
