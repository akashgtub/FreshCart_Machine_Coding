class Order:
    def __init__(self,order_id,allocation):
        self.order_id = order_id
        self.allocation=allocation
        self.status="PLACED"