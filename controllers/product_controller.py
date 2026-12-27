from services.product_validation_check import ProductValidationCheck
from services.stock_validation_check import StockValidationCheck
from repositories.main_repository import Repositary
class ProductController:
    def __init__(self):
        self.repo=Repositary()
        self.product_validation=ProductValidationCheck()
        self.stock_validation=StockValidationCheck()
    def controll(self,section,lst):
        if section=="P":
            product=self.product_validation.validate(lst[0],lst[1],lst[2],lst[3],lst[4],lst[5],lst[6])
            self.repo.add_product(product)
        else:
            batch=self.stock_validation.validate(self.repo.generate_batch_id(),lst[0],lst[1],lst[2],lst[3])
            self.repo.add_batch(batch)



