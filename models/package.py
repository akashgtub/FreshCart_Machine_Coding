class Package:
    def __init__(self,package_id):
        self.package_id = package_id
        self.products=[]
        self.total_volume=0
    def __str__(self):
        return f"Package ID: {self.package_id}, Products: {self.products}, Volume: {self.total_volume}"