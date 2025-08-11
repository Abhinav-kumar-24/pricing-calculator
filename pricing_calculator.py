while True:
    base_price = float(input("Enter the base price of the product (for 1 item): ₹ "))
    quantity = int(input("Enter the quantity of items: "))
    discount_percent = float(input("Enter discount percentage (%): "))
    tax_percent = float(input("Enter tax rate percentage (%): "))

    total_price = base_price * quantity
    discount_amount = (discount_percent / 100) * total_price
    price_after_discount = total_price - discount_amount
    tax_amount = (tax_percent / 100) * price_after_discount
    final_price = price_after_discount + tax_amount

    print("\n--- Pricing Summary ---")
    print(f"Base Price per item: ₹{base_price}")
    print(f"Quantity: {quantity}")
    print(f"\nTotal Price (before discount/tax): ₹{total_price}")  # extra line before this
    print(f"Discount Applied: ₹{discount_amount}")
    print(f"Price after Discount: ₹{price_after_discount}")
    print(f"Tax Applied: ₹{tax_amount}")
    print(f"Final Price to Pay: ₹{final_price}")

    more = input("\nDo you want to create another bill? (yes/no): ").strip().lower()
    if more != "yes":
        print("\nThank you for using the Pricing Calculator!")
        break
