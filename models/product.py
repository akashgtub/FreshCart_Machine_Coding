class Product:
    def __init__(self,product_code,product_name,category,price,length,breadth,height):
        self.product_code = product_code
        self.product_name = product_name
        self.category = category
        self.price = price
        self.length = length
        self.breadth = breadth
        self.height = height
    def __str__(self):
        return f"ProductCode: {self.product_code}, ProductName: {self.product_name}, Category: {self.category}, Price: {self.price}"
