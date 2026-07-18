from database import Database
from datetime import datetime

class Order:

    def __init__(self):

        self.orders = Database.get_orders()

    def place_order(self, customer, cart):

        if len(cart.get_items()) == 0:

            print("Cart is Empty.")

            return

        order = {

            "customer": customer["name"],
            "email": customer["email"],
            "items": cart.get_items(),
            "total": cart.get_total(),
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "status": "Order Placed"

        }

        self.orders.append(order)

        Database.save_orders(self.orders)

        print("\nOrder Placed Successfully!")

    def order_history(self, email):

        print("\n========== ORDER HISTORY ==========")

        found = False

        for order in self.orders:

            if order["email"] == email:

                found = True

                print("----------------------------")

                print("Date :", order["date"])

                print("Status :", order["status"])

                print("Items :")

                for item in order["items"]:

                    print(f"  {item['name']} - ₹{item['price']}")

                print("Total :", order["total"])

        if not found:

            print("No Orders Found.")