from services.packing_service import PackingService
class PackingController:
    def __init__(self):
        self.control=PackingService()
    def pack_control(self, order_id):
        try:
            packages = self.control.pack_order(order_id)
            print("Order Packed Successfully!")
            return packages
        except ValueError as e:
            print("Invalid Input:", e)
            return None