from services.stock_validation_check import StockValidationCheck
from repositories.main_repository import Repositary
class StockController:
    def __init__(self):
        self.repo=Repositary()
        self.c=StockValidationCheck()
    def controll(self,lst):
        stock=self.c.validate(lst)
        self.repo.add_batch(stock)


