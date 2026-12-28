from controllers.product_controller import ProductController
from models.product import Product
from controllers.order_controller import OrderController
class ProductView:
    def __init__(self):
        self.order_controller=OrderController()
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
class OrderView:
    def __init__(self):
        print()
        def display(self):
            customer_name=input("Enter Name: ")
            phone_number=input("Enter phone number: ")
            email=input("Enter email: ")
            customer_lst=[customer_name,phone_number,email]
            self.order_controller.controll(customer_lst)
            product_lst=[]
            quantity_lst=[]
            while(True):
                product_code=input("**if Shopping enough type Ak** OR Enter product code for which product you want to order: ")
                if product_code=="Ak":
                    break
                quantity=input("Enter quantity for that Product ")
                lst=[product_code,quantity]
                self.order_controller.product_availability(lst)
                product_lst.append(product_code)
                quantity_lst.append(quantity)
            price=self.order_controller.price_redirect(product_lst,quantity_lst)
            print("Total Price: ",price)
class CancelOrder:
    def display(self):
        while True:
            order_id=print("Enter Order ID: ")
            if self.order_controller.validate_order_id(order_id):
                if self.order_controller.cancel_order(order_id):
                    print("Order canceled")
                    break










