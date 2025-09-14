def calculate_cart_items(cart_items):
    if not cart_items:
        print("cart is empty")
    else:
        total_price=sum(cart_items.values())
        if len(cart_items)>5:
            discount=total_price*10/100
            total_price-=discount
        print(f"Total Price: {int(total_price)}")
cart_items = {
    'Laptop': 50000,
    'Headphones': 2000,
    'Mouse': 500,
    'Keyboard': 1500
}
calculate_cart_items(cart_items)