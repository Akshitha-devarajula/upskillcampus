class Payment:

    def process_payment(self, amount):

        print("\n========== PAYMENT ==========")

        print(f"Total Amount : ₹{amount}")

        print("1. Cash on Delivery")
        print("2. UPI")
        print("3. Debit Card")

        choice = input("Choose Payment Method : ")

        if choice == "1":
            print("Cash on Delivery Selected.")

        elif choice == "2":
            upi = input("Enter UPI ID : ")
            print(f"Payment Successful using {upi}")

        elif choice == "3":
            card = input("Enter Card Number : ")
            print(f"Payment Successful using Card ending with {card[-4:]}")

        else:
            print("Invalid Choice")
            return False

        return True