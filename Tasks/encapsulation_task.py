
class Product:

    total_products = 0

    def __init__(self, product_id, product_name, price, stock_quantity):

        self.product_id = product_id
        self.product_name = product_name

        self.__price = price
        self.__stock_quantity = stock_quantity

        Product.total_products += 1

  
    @property
    def price(self):
        return self.__price

  
    @price.setter
    def price(self, new_price):

        if new_price <= 0:
            raise ValueError("Price must be greater than zero")

        self.__price = new_price

   
    def purchase_product(self, quantity):

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self.__stock_quantity:
            raise ValueError("Insufficient stock")

        self.__stock_quantity -= quantity

        print("Purchase successful!")

  
    @property
    def stock_quantity(self):
        return self.__stock_quantity

   
    @stock_quantity.setter
    def stock_quantity(self, new_stock):

        if new_stock < 0:
            raise ValueError("Stock cannot be negative")

        self.__stock_quantity = new_stock



p1 = Product("P101", "Keyboard", 1200, 10)


print("Price:", p1.price)
print("Stock:", p1.stock_quantity)


p1.price = 1500


p1.purchase_product(2)


print("Updated Price:", p1.price)
print("Remaining Stock:", p1.stock_quantity)
