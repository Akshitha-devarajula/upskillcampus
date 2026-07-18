import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

USERS_FILE = os.path.join(BASE_DIR, "data", "users.json")
MENU_FILE = os.path.join(BASE_DIR, "data", "menu.json")
ORDERS_FILE = os.path.join(BASE_DIR, "data", "orders.json")


class Database:

    @staticmethod
    def load_data(file_path):
        try:
            if not os.path.exists(file_path):
                return []

            with open(file_path, "r") as file:
                data = file.read().strip()

                if not data:
                    return []

                return json.loads(data)

        except Exception as e:
            print("Error loading data:", e)
            return []

    @staticmethod
    def save_data(file_path, data):
        try:
            with open(file_path, "w") as file:
                json.dump(data, file, indent=4)

        except Exception as e:
            print("Error saving data:", e)

    @staticmethod
    def get_users():
        return Database.load_data(USERS_FILE)

    @staticmethod
    def save_users(users):
        Database.save_data(USERS_FILE, users)

    @staticmethod
    def get_menu():
        return Database.load_data(MENU_FILE)

    @staticmethod
    def save_menu(menu):
        Database.save_data(MENU_FILE, menu)

    @staticmethod
    def get_orders():
        return Database.load_data(ORDERS_FILE)

    @staticmethod
    def save_orders(orders):
        Database.save_data(ORDERS_FILE, orders)