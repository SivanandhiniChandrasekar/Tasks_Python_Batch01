class Product():
    total_products = 0
    def __init__(self,product_id,product_name,price,stock_quantity,total_products):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.stock_quantity = stock_quantity
        Product.total_products +=1 
        # TODO: initiate the attributes
        
    def update_price(self, product_name, updated_price):
        if not product_name:
            print("product name cannot be found")
            return
        if product_name !=self.product_name:
                    print("product not found")
                    return
        if int(updated_price)> 0  and updated_price.isdigit():
            self.price = int(updated_price)
            print("price updated")
        else:
             print("price invalid") 
        
    def purchase_product(self):
        if self.stock_quantity == 0:
             print("product is out of stock")
        self.stock_quantity-=1
        print("product purchased successfully")
        # todo
        
    def display_details(self):
         print("product_id=",self.product_id)
         print("product_name=",self.product_name)
         print("product_price=",self.price)
         print("stock_quantity=",self.stock_quantity)
         print("total_products=",Product.total_products)

p1=Product(101,"smartphone","35000",5,2)
p2=Product(102,"Iphone","80000",2,3)
p1.display_details()

p1.update_price("smartphone","40000")

p1.purchase_product()
p1.display_details()        
                 