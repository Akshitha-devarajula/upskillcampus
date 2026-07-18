class Cart:
    def __init__(self):
        self.items = []

    def add_to_cart(self, food_item):
        self.items.append(food_item)
        print(f"\n{food_item['name']} added to cart successfully!")

    def remove_from_cart(self, item_id):
        for item in self.items:
            if item["id"] == item_id:
                self.items.remove(item)
                print("\nItem removed from cart.")
                return
        print("\nItem not found in cart.")

    def view_cart(self):
        if not self.items:
            print("\nYour cart is empty.")
            return

        print("\n========== YOUR CART ==========")
        total = 0

        for index, item in enumerate(self.items, start=1):
            print(f"{index}. {item['name']} - ₹{item['price']}")
            total += item["price"]

        print("--------------------------------")
        print(f"Total Amount : ₹{total}")

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["price"]
        return total

    def clear_cart(self):
        self.items.clear()
        print("\nCart cleared successfully.")

    def get_cart_items(self):
        return self.items

    def is_empty(self):
        return len(self.items) == 0