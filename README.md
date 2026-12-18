# Python Gundam Shop

A command-line shopping app for a Gundam model store, written in Python. Customers browse five product categories, add kits to a cart, edit or remove items, and check out with a membership discount and GST on a formatted receipt.

Group project for the Diploma in AI & Data Engineering (Nanyang Polytechnic), by **Habib** (group leader), **Ryan Yong** and **Alexander**.

---

## Features

- **Product catalogue** in 5 categories: Perfect Grade, Real Grade, Master Grade, Mecha Girl and Motorised (4 kits each)
- **Shopping cart:** add items with quantities, and add more of an item already in the cart
- **Cart editing:** change quantities or remove items
- **Checkout** with membership discounts and **8% GST**
- **Formatted receipt** with aligned columns, subtotals and totals
- **Input validation** everywhere: invalid choices and non-numbers are rejected and the user is asked again

| Membership | Discount |
|---|---|
| Gold | 15% |
| Silver | 10% |
| Bronze | 5% |
| None | 0% |

## Running it

Needs Python 3, with no extra libraries.

```bash
python main.py
```

## Example checkout

A Gold member buying 1 × Unicorn Gundam and 2 × Freedom Gundam:

```text
Items                         Item Price       Qty      Subtotal
----------------------------------------------------------------------
Unicorn Gundam                     $64.0         1        $64.00
Freedom Gundam                    $410.0         2       $820.00

----------------------------------------------------------------------
Total price before discount & GST:                          $884.00
Price after Membership discount:                            $795.60
Gst after discount:                                          $63.65
Total Payable:                                              $859.25
----------------------------------------------------------------------
```

## How it works

```mermaid
flowchart TD
    A[Main menu<br/>catalogue shown] -->|1. Add item| B[Choose category] --> C[Choose kit + quantity] --> A
    A -->|2. Remove item| D[Edit cart<br/>add · change qty · remove] --> A
    A -->|3. Cart / checkout| E[View cart or check out]
    E -->|View| D
    E -->|Check out| F[Choose membership] --> G[Receipt<br/>discount + 8% GST]
    A -->|4. Exit| H[End]
```

| File | Contents |
|---|---|
| [`main.py`](main.py) | Program logic: input validation, shop, cart, editing, checkout and receipt |
| [`menus.py`](menus.py) | All menu and catalogue display functions |
| [`Dictionaries.py`](Dictionaries.py) | Product data (name and price per category) and membership multipliers |

### Key functions

| Function | What it does |
|---|---|
| `option_validation()` | Asks a question and keeps re-prompting until the answer is a valid option. Ignores spaces and capital letters |
| `gundam_shop()` | Lets the user pick a category and sends them to the item list |
| `add_item()` | Lists a category's kits, asks for a quantity, and adds the item to the cart or increases its quantity |
| `edit_cart()` | Adds more items, changes a quantity, or removes an item from the cart |
| `cart_interface()` | Views the cart with subtotals and a total, or starts checkout |
| `cart_checkout()` | Asks for the membership type and lists the items being bought |
| `checkout_receipt()` | Applies the discount, adds 8% GST and prints the aligned receipt |

The cart is a dictionary that maps each item name to `[price, quantity]`.

## Testing

- **Unit testing:** each function was tested on its own to check it behaved correctly
- **Integration testing:** functions were then tested together to catch problems between them
- **Usability testing:** real users tried the program. One found the output hard to read, so the display was reformatted to be clearer

## Team

| Member | Contributions |
|---|---|
| **Habib** (group leader) | Assigned and tracked tasks; tested the program thoroughly and fixed coding and logic errors |
| **Alexander** | Planned the outline and structure of the code; made a flowchart and broke the work into smaller tasks |
| **Ryan Yong** | Improved the user experience: formatting, indentation, consistent naming, clear output and error messages, comments and documentation |
