from repositories.main_repository import Repositary
from models.package import Package
class PackingService:
    def __init__(self):
        self.repo=Repositary()
    def pack_order(self, order_id):
        if order_id not in self.repo.orders:
            raise ValueError("Invalid Order_id. Order_id does not exist")
        order = self.repo.orders[order_id]
        if order.status == "PACKED":
            raise ValueError("This order is already packed")
        package = Package(self.repo.generate_package_id())
        capacity = 2000
        for item in order.allocation:
            batch = item["batch"]
            quantity = item["quantity"]
            product = self.repo.products[batch.product_code]
            volume = product.length * product.breadth * product.height
            if volume > capacity:
                raise ValueError("Product volume exceeds package capacity")
            for i in range(quantity):
                if package.total_volume + volume > capacity:
                    self.repo.add_package(package)
                    package = Package(self.repo.generate_package_id())
                package.total_volume += volume
                package.products.append(product.product_name)
        if package.products:
            self.repo.add_package(package)
        order.status = "PACKED"
        return self.repo.packages
