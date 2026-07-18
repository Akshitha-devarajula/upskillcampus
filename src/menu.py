from database import Database

class Menu:

    def __init__(self):
        self.menu = Database.get_menu()

    def display_menu(self):
        print("\n========== FOOD MENU ==========")

        for item in self.menu:
            print(f"{item['id']}. {item['name']} - ₹{item['price']}")

    def search_item(self, item_id):

        for item in self.menu:
            if item["id"] == item_id:
                return item

        return None