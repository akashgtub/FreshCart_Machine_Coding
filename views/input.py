from controllers.product_controller import ProductController
from models.product import Product
class ProductView:
    def __init__(self):
        self.control=ProductController()
    def display(self):
        product_code=input("Enter product code: ")
        product_name=input("Enter product name: ")
        category=input("Enter category: ")
        price=int(input("Enter price: "))
        length=int(input("Enter length: "))
        breadth=int(input("Enter breadth: "))
        height=int(input("Enter height: "))
        lst=[product_code,product_name,price,length,breadth,height]
        self.control.controll("P",lst)
class BatchView:
    def __init__(self):
        print()
    def display(self):
        product_code=input("Enter product code: ")
        quantity_received=int(input("Enter quantity received: "))
        received_date=input("Enter received date: ")
        expiry_date=input("Enter expiry date: ")


