from repositories.main_repository import Repositary
class OrderValidation:
    def __init__(self):
        self.repo=Repositary()
    def validate(self,lst):
        product_lst=self.repo.get_product_code()
        if lst[0] not in product_lst:
            raise ValueError("Enter a Valid Product Code")
        if lst[1]>self.repo.get_quantity(lst[0):
            q=self.repo.get_quantity(lst[0])
            raise ValueError(f"Not Much Quntity for this Product Available , Available: {q}")
    
