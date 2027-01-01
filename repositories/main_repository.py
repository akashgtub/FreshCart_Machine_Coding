class Repositary:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    def __init__(self):
        if hasattr(self, "_initialized"):
            return
        self.products={}
        self.batches={}
        self.next_batch_id=1
        self.next_order_id=1
        self.orders={}
        self.packages={}
        self.package_id=1
        self._initialized = True
    def generate_package_id(self):
        package_code=self.package_id
        self.package_id+=1
        return package_code
    def add_package(self,package):
        self.packages[package.package_id]=package
    def get_allocation(self,order_id):
        order_id=int(order_id)
        if order_id in self.orders:
            return self.orders[order_id].allocation
        return None
    def get_batch(self):
        return self.batches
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
        return self.products.keys()
    def add_batch(self,batch):
        self.batches[batch.batch_id]=batch
    def get_products(self):
        return self.products
    def get_quantity(self,product_id):
        total=0
        for batch in self.batches.values():
            if batch.product_code==product_id:
                total+=batch.quantity_received
        return total
    def sorted_batch(self,product_code):
        sorted_lst=[]
        for batch in self.batches.values():
            if batch.product_code==product_code:
                sorted_lst.append(batch)
        return sorted(sorted_lst, key=lambda b:b.expiry_date)
    def get_amount(self,product_code):
        return self.products[product_code].price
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
                quantity -= available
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
            self.batches[batch.batch_id]=batch





