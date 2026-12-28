from services.customer_detail_validation import Customer_Detail_Validation
from views.product_display import ProductDisplay
from services.order_validation import OrderValidation
class OrderController:
    def __init__(self):
        self.display=ProductDisplay()
        self.validation=OrderValidation()
        self.service=Customer_Detail_Validation()

    def controll(self,lst):
        self.service.validate(lst)
        self.display.product_display
    def product_availability(self,lst):
        self.validation.quantity_validation(lst)
    def price_redirect(self,product_lst,quantity_lst):
        pass

