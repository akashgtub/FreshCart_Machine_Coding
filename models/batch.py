class Batch:
    def __init__(self,batch_id,product_code,quantity_received,received_date,expiry_date,quantity_held=0):
        self.batch_id = batch_id
        self.product_code = product_code
        self.quantity_received = quantity_received
        self.received_date = received_date
        self.expiry_date = expiry_date
        self.quantity_held = quantity_held
    def quantity_free(self):
        return self.quantity_received-self.quantity_held
    def __str__(self):
        return f"Batch_id: {self.batch_id}, Product_code: {self.product_code}, Expiry_Date: {self.expiry_date}, Quantity_received: {self.quantity_received}"