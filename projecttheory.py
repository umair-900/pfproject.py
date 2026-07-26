# E-Commerce Cart & Discount Engine

# Valid promo codes (Set)
promo_codes = {"SAVE10", "WELCOME", "UFA20"}

# Shopping cart (List of Dictionaries)
cart = []

# ---------------- MAIN PROGRAM ----------------

n = int(input("How many products do you want to add? "))

# Function to add products
def add_product():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    cart.append(product)

# Add products
for i in range(n):
    print("\nProduct", i + 1)
    add_product()

# Function to calculate total
def calculate_total():
    total = 0

    for product in cart:
        total += product["price"] * product["quantity"]

    return total

# Calculate bill
total = calculate_total()
print("\nTotal Bill:", total)

# Function to apply discount
def apply_discount(total):
    code = input("Enter promo code (or press Enter to skip): ")

    if code in promo_codes:

        if total >= 5000:
            discount = total * 0.20
        elif total >= 3000:
            discount = total * 0.10
        elif total >= 1000:
            discount = total * 0.05
        else:
            discount = 0

        print("Promo code applied!")
    else:
        discount = 0
        print("Invalid or no promo code.")

    return total - discount

# Apply discount
total = apply_discount(total)
print("After Discount:", total)

# Function to apply tax
def apply_tax(total):
    region = input("Enter region (Punjab/Sindh): ")

    if region.lower() == "punjab":
        tax = total * 0.16
    elif region.lower() == "sindh":
        tax = total * 0.15
    else:
        tax = total * 0.10

    return total + tax

# Apply tax
total = apply_tax(total)
print("Final Bill (with Tax):", total)

# Function to save cart
def save_cart():
    file = open("cart.txt", "w")

    for product in cart:
        file.write(
            product["name"] + ", " +
            str(product["price"]) + ", " +
            str(product["quantity"]) + "\n"
        )

    file.close()
    print("Cart saved successfully!")

# Save cart (last step)
save_cart()