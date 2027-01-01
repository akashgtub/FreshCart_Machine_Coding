from controllers.product_controller import ProductController
from models.product import Product
from controllers.order_controller import OrderController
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
        lst=[product_code,product_name,category,price,length,breadth,height]
        self.control.controll("P",lst)
from controllers.stock_controller import StockController
class BatchView:
    def __init__(self):
        self.stock_control=StockController()
    def display(self):
        product_code=input("Enter product code: ")
        quantity_received = int(input("Enter quantity received (number): "))
        received_date = input("Enter received date (YYYY-MM-DD): ")
        expiry_date = input("Enter expiry date (YYYY-MM-DD): ")
        lst=[product_code,quantity_received,received_date,expiry_date]
        self.stock_control.controll(lst)
class OrderView:
    def __init__(self):
        self.order_controller = OrderController()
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
        if len(product_lst) == 0:
            print("Please select at least one product.")
            return
        price = self.order_controller.price_redirect(product_lst, quantity_lst)
        print("Total Price:", price)
        order_id = self.order_controller.create_order_redirect(product_lst, quantity_lst)
        if order_id is not None:
            print("Order Placed Successfully!")
            print("Order ID:", order_id)
class CancelOrder:
    def __init__(self):
        self.order_controller = OrderController()
    def display(self):
        while True:
            order_id=input("Enter Order ID: ")
            if self.order_controller.validate_cancel_order(order_id):
                if self.order_controller.cancel_order_redirect(order_id):
                    print("Order canceled")
                    break










