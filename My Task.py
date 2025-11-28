
class CoffeeShop:
    def __init__(self):
        self.menu = {
            "Espresso": 300,
            "Americano": 350,
            "Latte": 450,
            "Cappuccino": 450,
            "Mocha": 500,
            "Flat White": 480
        }
        self.orders = []

    def show_menu(self):
        print("\n----- COFFEE MENU -----")
        for idx, (item, price) in enumerate(self.menu.items(), start=1):
            print(f"{idx}. {item} - Rs {price}")
        print("------------------------\n")

    def take_order(self):
        while True:
            self.show_menu()
            choice = input("Select an item number (or 'q' to quit): ").strip()

            if choice.lower() == 'q':
                break

            if not choice.isdigit() or int(choice) not in range(1, len(self.menu) + 1):
                print("Invalid selection. Try again.\n")
                continue

            item_name = list(self.menu.keys())[int(choice) - 1]
            price = self.menu[item_name]

            try:
                qty = int(input(f"Enter quantity for {item_name}: "))
                if qty <= 0:
                    print("Quantity must be positive.\n")
                    continue
            except ValueError:
                print("Invalid quantity.\n")
                continue

            self.orders.append({
                "item": item_name,
                "qty": qty,
                "price": price
            })

            print(f"Added {qty} x {item_name} to order.\n")

    def generate_bill(self):
        if not self.orders:
            print("No items ordered.")
            return

        print("\n======= BILL SUMMARY =======")
        total = 0
        for order in self.orders:
            line_total = order["qty"] * order["price"]
            total += line_total
            print(f"{order['item']} (x{order['qty']}) - Rs {line_total}")

        tax = round(total * 0.08)   # 8% tax
        grand_total = total + tax

        print("----------------------------")
        print(f"Subtotal: Rs {total}")
        print(f"Tax (8%): Rs {tax}")
        print(f"Total: Rs {grand_total}")
        print("============================\n")

    def run(self):
        print("Welcome to Python Coffee Shop!")
        self.take_order()
        self.generate_bill()
        print("Thank you for visiting!\n")


# ================================
# Run the application
# ================================

if __name__ == "__main__":
    shop = CoffeeShop()
    shop.run()
