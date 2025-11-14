class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - ${self.price} (Qty: {self.quantity})"

class Store:
    def __init__(self):
        self.__inventory = []     
        self.__total_earnings = 0  

    def add_product(self, name, price, quantity):
        self.__inventory.append(Product(name, price, quantity))
        print(f"Product '{name}' added successfully!")

    def show_inventory(self):
        print("\n--- Available Stock ---")
        if not self.__inventory:
            print("No products available.")
        else:
            for p in self.__inventory:
                print(p)
        print()

    def purchase_product(self, name, quantity):
        for product in self.__inventory:
            if product.name.lower() == name.lower():
                if product.quantity >= quantity:
                    product.quantity -= quantity
                    cost = product.price * quantity
                    self.__total_earnings += cost
                    print(f"Purchased {quantity} of '{product.name}' for ${cost}")
                    self.update_stock(product)  
                    return
                else:
                    print("Not enough stock available.")
                    return
        print("Product not found.")

    def update_stock(self, product):
        print(f"Stock updated for {product.name}: {product.quantity} left.")

    def show_earnings(self):
        print(f"Total Earnings: ${self.__total_earnings}")

if __name__ == "__main__":
    store = Store()

    store.add_product("Laptop", 800, 5)
    store.add_product("Mouse", 25, 20)
    store.add_product("Keyboard", 40, 15)
    store.show_inventory()
    store.purchase_product("Laptop", 2)
    store.purchase_product("Mouse", 5)
    store.purchase_product("Keyboard", 20)  
    store.show_inventory()
    store.show_earnings()
