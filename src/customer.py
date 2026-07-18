from database import Database

class Customer:

    def __init__(self):
        self.users = Database.get_users()

    def register(self):
        print("\n===== Customer Registration =====")

        name = input("Enter Name: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone Number: ")
        password = input("Create Password: ")

        for user in self.users:
            if user["email"] == email:
                print("Email already exists!")
                return

        customer = {
            "name": name,
            "email": email,
            "phone": phone,
            "password": password
        }

        self.users.append(customer)
        Database.save_users(self.users)

        print("\nRegistration Successful!")

    def login(self):
        print("\n===== Customer Login =====")

        email = input("Email: ")
        password = input("Password: ")

        for user in self.users:
            if user["email"] == email and user["password"] == password:
                print(f"\nWelcome {user['name']}!")
                return user

        print("Invalid Email or Password!")
        return None