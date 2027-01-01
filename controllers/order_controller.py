from services.customer_detail_validation import Customer_Detail_Validation
from views.product_display import ProductDisplay
from services.order_validation import OrderValidation
class OrderController:
    def __init__(self):
        self.display=ProductDisplay()
        self.validation=OrderValidation()
        self.service=Customer_Detail_Validation()
    def controll(self,lst):
        try:
            self.service.validate(lst)
            self.display.product_display
        except ValueError as e:
            print(f"Invalid Input: {e}")
            return
    def product_availability(self,lst):
        self.validation.quantity_validation(lst)
    def price_redirect(self,product_lst,quantity_lst):
        return self.validation.calculate_price(product_lst,quantity_lst)
    def cancel_order_redirect(self,order_id):
        try:
            self.validation.cancel_order(order_id)
            return True
        except ValueError as e:
            print("Invalid Order ID: ",e)
            return False
    def validate_cancel_order(self, order_id):
        try:
            return self.validation.check_availabe_order_id(order_id)
        except ValueError as e:
            print("Invalid Order ID:", e)
            return False
    def create_order_redirect(self, product_lst, quantity_lst):
        try:
            return self.validation.create_order(product_lst, quantity_lst)
        except ValueError as e:
            print("Invalid Input:", e)
            return None


