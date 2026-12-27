from models.product import Product
class ProductValidationCheck:
    def validate(self,product_code,product_name,category,price,length,breadth,height):
       try:
           if price<=0:
               raise ValueError("Enter a Valid Price")
       except ValueError as e:
           print("Error: ",e)
       try:
           if length<=0:
               raise ValueError("Enter a Valid Length")
           if breadth<=0:
               raise ValueError("Enter a Valid Breadth")
           if height<=0:
               raise ValueError("Enter a Valid Height")
       except ValueError as e:
           print("Error: ",e)
       return Product(product_code,product_name,category,price,length,breadth,height)


