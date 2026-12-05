"""
Practice dictionaries and loops.

Products and prices:
    products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}

Ask the user for 3 products.

Calculate total price.

Print:
    Your basket: apple, banana, milk
    Total price: 12 TL

If a product doesn’t exist → print warning.

"""
# Create products and prices dictionaries.
products = {"apple": 3, "banana": 5, "bread": 2, "milk": 4}
basket_products = []

# Ask the user for 3 products.
# User basket product ask.
products_counter = 0
while products_counter < 3:
    # Get user input for products
    input_new_products = input(f"Please enter {products_counter+1}.product: ")
    if input_new_products in products.keys():
        # Add the product to the basket and increment the counter
        basket_products.append(input_new_products)
        products_counter += 1
    else:
        # Print a warning message for incorrect entry
        print("Incorrect entry!!!",end=" ")
else:
    # Calculate total price and print the basket and total price.
    total_price = 0
    for basket_item in basket_products:
        total_price += products[basket_item]
    
    # Print the basket and total price.
    print(f"Your basket: {basket_products}\nTotal Price: {total_price}")

# Wait for user input before exiting the program.
input("Please press a button for exit...")
