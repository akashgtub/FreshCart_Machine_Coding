from repositories.main_repository import Repositary
from services.calculate_discount import CalculateDiscount
from models.order import Order
class OrderValidation:
    def __init__(self):
        self.repo=Repositary()
        self.discount=CalculateDiscount
    def validate(self,lst):
        product_lst=self.repo.get_product_code()
        if lst[0] not in product_lst:
            raise ValueError("Enter a Valid Product Code")
        if int(lst[1])>self.repo.get_quantity(lst[0]):
            q=self.repo.get_quantity(lst[0])
            raise ValueError(f"Not Much Quntity for this Product Available , Available: {q}")
    def quantity_validation(self,lst):
        if int(lst[1])>self.repo.get_quantity(lst[0]):
            raise ValueError("Not Such much Available quantity for that Product")
    def calculate_price(self,product_lst,quantity_lst):
        price=0
        for product_code, quantity in zip(product_lst, quantity_lst):
            product = self.repo.products[product_code]
            price += product.price * int(quantity)
        return price
    def check_availabe_order_id(self, order_id):
        orders = self.repo.get_orders()
        order_id = int(order_id)
        return order_id in orders
    def cancel_order(self, order_id):
        order_id = int(order_id)
        if order_id not in self.repo.orders:
            raise ValueError("Invalid Order ID. Order does not exist.")
        order = self.repo.orders[order_id]
        if order.status == "CANCELLED":
            raise ValueError("Order is already cancelled")
        if order.status == "PACKED":
            raise ValueError("Packed order cannot be cancelled")
        self.repo.restore_stock(order.allocation)
        order.status = "CANCELLED"
        return True
    def create_order(self, product_lst, quantity_lst):
        allocation = []
        for product_code, quantity in zip(product_lst, quantity_lst):
            stock_allocation = self.repo.remove_stock(product_code, int(quantity))
            allocation.extend(stock_allocation)
        order_id = self.repo.generate_order_id()
        order = Order(order_id, allocation)
        self.repo.orders[order_id] = order
        return order_id


