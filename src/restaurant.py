from database import Database

class Restaurant:

    def __init__(self):
        self.menu = Database.get_menu()

    def display_restaurants(self):

        print("\n========== Restaurants ==========")

        restaurants = [
            "1. Paradise",
            "2. KFC",
            "3. Domino's",
            "4. Bawarchi"
        ]

        for restaurant in restaurants:
            print(restaurant)

    def display_menu(self):

        print("\n========== Menu ==========")

        for item in self.menu:
            print(
                f"{item['id']}. {item['name']} - ₹{item['price']}"
            )