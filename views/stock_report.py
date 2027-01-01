from repositories.main_repository import Repositary
class StockReport:
    def __init__(self):
        self.repo=Repositary()
    def display(self):
        batches=self.repo.get_batch()
        for batch in batches.values():
            print(batch)