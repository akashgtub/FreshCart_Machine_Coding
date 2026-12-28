class Repositary:
    def __init__(self):
        self.products={}
        self.batches={}
        self.next_batch_id=1
        self.next_order_id=1
        self.orders={}
    def get_allocation(self,order_id):
        for order in self.orders:
            if order.order_id==order_id:
                return order.allocation
            break
        return None
    def get_batch(self):
        return batches
    def generate_batch_id(self):
        batch_id=self.next_batch_id
        self.next_batch_id+=1
        return batch_id
    def generate_order_id(self):
        order_id=self.next_order_id
        self.next_order_id+=1
        return order_id
    def get_orders(self):
        return self.orders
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
    def sorted_batch(self,product_code):
        sorted_lst=[]
        for batch in self.batches:
            if batch.product_code==product_code:
                sorted_lst.append(batch)
        return sorted(sorted_lst,key=lambda b:b.expiry_date)
    def get_amount(self,product_code):
        price=0
        for batch in self.batches:
            price=batch.price
            break
        return price
    def remove_stock(self,product_code,quantity):
        sorted_lst=self.sorted_batch(product_code)
        allocation=[]
        for batch in sorted_lst:
            if quantity<=0:
                break
            available=batch.quantity_received
            if available<=0:
                continue
            if available<=quantity:
                allocation.append({"batch":batch,"quantity":available})
                del self.batches[batch.batch_code]
            else:
                batch.quantity_received-=quantity
                allocation.append({"batch": batch, "quantity": quantity})
                quantity=0
        if quantity>0:
            raise ValueError("InSufficient Stock")
        return allocation
    def restore_stock(self,allocation):
        for item in allocation:
            batch=item["batch"]
            batch.quantity_received+=item["quantity"]
            self.batches[batch.batch_code]=batch





