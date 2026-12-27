class Repositary:
    def __init__(self):
        self.products={}
        self.batches={}
        self.next_batch_id=1
    def generate_batch_id(self):
        batch_id=self.next_batch_id
        self.next_batch_id+=1
        return batch_id
    def add_product(self,product):
        self.products[product.product_code]=product
    def get_product_code(self):
        return self.product_code
    def add_batch(self,batch):
        self.batches[batch.batch_code]=batch
    def get_products(self):
        return self.products
    def get_quantity(self,product_id):
        total=0
        for batch in self.batches:
            if batch.product_code==product_id:
                total+=batch.quantity_received
        return total


