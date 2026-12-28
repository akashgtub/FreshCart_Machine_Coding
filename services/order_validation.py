from repositories.main_repository import Repositary
class OrderValidation:
    def __init__(self):
        self.repo=Repositary()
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
            pass
        





