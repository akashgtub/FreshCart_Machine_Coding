from services.stock_validation_check import StockValidationCheck
from repositories.main_repository import Repositary
class StockController:
    def __init__(self):
        self.repo=Repositary()
        self.c=StockValidationCheck()
    def controll(self,lst):
        try:
            stock=self.c.validate(lst[0],lst[1],lst[2],lst[3])
            self.repo.add_batch(stock)
        except ValueError as e:
            print("Invalid Input: ",e)

