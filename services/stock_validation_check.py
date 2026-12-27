from repositories.main_repository import Repositary
from models.batch import Batch
class StockValidationCheck:
    def __init__(self):
        self.repo=Repositary()
    def validate(self,product_code,quantity_received,received_date,expiry_date):
            repo_lst=self.repo.get_product_code()
            if product_code not in repo_lst:
                raise ValueError("Product Does not Exists")
            if quantity_received<=0:
                raise ValueError("Quantity Will not be Zero ")
            return Batch(self.repo.generate_batch_id(),product_code,quantity_received,received_date,expiry_date)







