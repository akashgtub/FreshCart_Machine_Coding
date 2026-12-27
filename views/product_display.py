from models.product import Product
from repositories.main_repository import Repositary
class ProductDisplay:
    def __init__(self):
        self.repo = Repositary()
        self.product=Product()
    def product_display(self):
        products=self.repo.get_products()
        for p in products:
            print(p)


