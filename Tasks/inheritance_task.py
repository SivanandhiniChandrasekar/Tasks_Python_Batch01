

class Product:

    def __init__(self, product_id, product_name, price):

        self.product_id = product_id
        self.product_name = product_name
        self.__price = price

    
    def display_details(self):

        print("Product ID:", self.product_id)
        print("Product Name:", self.product_name)
        print("Price:", self.__price)

    
    def update_price(self, new_price):

        if new_price <= 0:
            raise ValueError("Price must be greater than zero")

        self.__price = new_price
        print("Price updated successfully!")



class PhysicalProduct(Product):

    def __init__(self, product_id, product_name, price, stock_quantity):

        super().__init__(product_id, product_name, price)

        if stock_quantity < 0:
            raise ValueError("Stock cannot be negative")

        self.__stock_quantity = stock_quantity

    def purchase_product(self, quantity):

        if quantity <= 0:
            print("Invalid quantity!")
        elif quantity > self.__stock_quantity:
            print("Insufficient stock!")
        else:
            self.__stock_quantity -= quantity
            print("Purchase successful!")

    
    def display_details(self):

        super().display_details()
        print("Stock Quantity:", self.__stock_quantity)



class DigitalProduct(Product):

    def __init__(self, product_id, product_name, price, file_size_mb):

        super().__init__(product_id, product_name, price)

        self.file_size_mb = file_size_mb

   
    def display_details(self):

        super().display_details()
        print("File Size:", self.file_size_mb, "MB")



p1 = PhysicalProduct("P101", "Keyboard", 1200, 10)
p2 = PhysicalProduct("P102", "Mouse", 500, 20)


p3 = DigitalProduct("D101", "Python E-Book", 499, 25)
p4 = DigitalProduct("D102", "Python Course", 999, 100)


p1.display_details()

p1.purchase_product(2)

print()

p3.display_details()
