from repositories.main_repository import Repositary
from services.calculate_discount import CalculateDiscount
from models.order import Order
class OrderValidation:
    def __init__(self):
        self.repo=Repositary()
        self.discount=CalculateDiscount
        self.order=Order()
    def validate(self,lst):
        product_lst=self.repo.get_product_code()
        if lst[0] not in product_lst:
            raise ValueError("Enter a Valid Product Code")
        if lst[1]>self.repo.get_quantity(lst[0]):
            q=self.repo.get_quantity(lst[0])
            raise ValueError(f"Not Much Quntity for this Product Available , Available: {q}")
    def quantity_validation(self,lst):
        if lst[1]>self.repo.get_quantity(lst[0]):
            raise ValueError("Not Such much Available quantity for that Product")
    def calculate_price(self,product_lst,quantity_lst):
        price=0.0
        for product_code,quantity in product_lst,quantity_lst:
            amount=self.repo.get_amount(product_code)
            p=(quantity*(amount(100-self.discount.calculate_discount(product_code)))/100)
            allocation=self.repo.remove_stock(product_code,quantity)
            next_order_id=self.repo.generate_order_id()
            order=self.order(next_order_id,allocation)
            self.repo.orders[next_order_id]=order
            price+=p
        return price
    def check_availabe_order_id(self,order_id):
        orders=self.repo.get_orders()
        for order in orders:
            if order.order_id==order_id:
                return True
        return False
    def cancel_order(self,order_id):
        allocation=self.repo.get_order_id(order_id)
        self.repo.restore_stock(allocation)
        return True






