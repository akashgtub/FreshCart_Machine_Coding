from controllers.packing_controller import PackingController
class PackageView:
    def __init__(self):
        self.pack=PackingController()
    def package_view(self):
        order_id=int(input("Enter Order_Id: "))
        packages=self.pack.pack_control(order_id)
        if packages is None:
            return
        for package in packages:
            print(package)
