class ItemToPurchase:
    def __init__(
        self,
        item_name: str = "none",
        item_price: int = 0,
        item_quantity: int = 0,
        item_description: str = "none",
    ):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def __eq__(self, other):
        if isinstance(other, ItemToPurchase):
            return self.item_name == other.item_name
        return False

    def get_total_cost(self):
        return self.item_price * self.item_quantity

    def print_item_cost(self):
        total_cost = self.get_total_cost()
        print(
            f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${total_cost}"
        )

    def print_item_description(self):
        print(f"{self.item_name}: {self.item_description}")


class ShoppingCart:
    def __init__(
        self,
        customer_name: str = "none",
        current_date: str = "January 1, 2016",
        cart_items: list[ItemToPurchase] = [],
    ):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = cart_items

    def __is_item_name_in_cart(self, name: str):
        for item in self.cart_items:
            if item.item_name == name:
                return True
        return False

    def print_credentials(self):
        print(f"\nCustomer name: {self.customer_name}")
        print(f"Today's date: {self.current_date}\n")

    def print_name_and_date(self):
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")

    def add_item(self, *items: ItemToPurchase):
        self.cart_items.extend(items)

    def remove_item(self, item_name: str):
        if self.__is_item_name_in_cart(item_name):
            self.cart_items = [
                item for item in self.cart_items if item.item_name != item_name
            ]
        else:
            print(f"Item not found in cart. Nothing removed.")

    def modify_item(self, requested_item: ItemToPurchase):
        if requested_item in self.cart_items:
            for item in self.cart_items:
                if item.item_name == requested_item.item_name:
                    item.item_quantity = requested_item.item_quantity
        else:
            print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        num_items = sum(item.item_quantity for item in self.cart_items)
        return num_items

    def get_cost_of_cart(self):
        return sum(item.get_total_cost() for item in self.cart_items)

    def print_total(self):
        total_cost = self.get_cost_of_cart()
        cart_size = self.get_num_items_in_cart()
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {cart_size}\n")
        if self.cart_items:
            for item in self.cart_items:
                item.print_item_cost()
        else:
            print(f"SHOPPING CART IS EMPTY")
        print(f"\nTotal: ${total_cost}\n")

    def print_descriptions(self):
        if self.cart_items:
            for item in self.cart_items:
                item.print_item_description()
        else:
            print(f"SHOPPING CART IS EMPTY")


def print_menu():
    print(
        f"MENU\na - Add item to cart\nr - Remove item from cart\nc - Change item quantity\ni - Output items' descriptions\no - Output shopping cart\nq - Quit\n"
    )


def execute_menu(choice: str, cart: ShoppingCart):
    if choice == "a":
        print(f"\nADD ITEM TO CART")
        item_name = input(f"Enter the item name:\n")
        item_description = input(f"Enter the item description:\n")
        item_price = int(input(f"Enter the item price:\n"))
        item_quantity = int(input(f"Enter the item quantity:\n"))
        new_item = ItemToPurchase(
            item_name, item_price, item_quantity, item_description
        )
        cart.add_item(new_item)
        print("")
        print_menu()
    elif choice == "r":
        print(f"\nREMOVE ITEM FROM CART")
        item_name = input(f"Enter name of item to remove:\n")
        cart.remove_item(item_name)
        print("")
        print_menu()
    elif choice == "c":
        print(f"\nCHANGE ITEM QUANTITY")
        item_name = input(f"Enter the item name:\n")
        item_quantity = int(input(f"Enter the new quantity:\n"))
        changed_quantity_item = ItemToPurchase(
            item_name=item_name, item_quantity=item_quantity
        )
        cart.modify_item(changed_quantity_item)
        print("")
        print_menu()
    elif choice == "i":
        print(f"OUTPUT ITEMS' DESCRIPTIONS")
        cart.print_name_and_date()
        print(f"\nItem Descriptions")
        cart.print_descriptions()
        print("")
        print_menu()
    elif choice == "o":
        print("OUTPUT SHOPPING CART")
        cart.print_total()
        print_menu()
    elif choice == "q":
        return
    else:
        pass


def run_interface():
    user_name = input(f"Enter customer's name:\n")
    user_date = input(f"Enter today's date:\n")
    cart = ShoppingCart(customer_name=user_name, current_date=user_date)
    cart.print_credentials()
    print_menu()
    user_choice = ""
    while user_choice != "q":
        user_choice = input(f"Choose an option:\n")
        execute_menu(user_choice, cart)
       
if __name__ ==  "__main__":
    run_interface()

