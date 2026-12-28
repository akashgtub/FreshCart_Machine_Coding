from datetime import date
class CalculateDiscount:
    def calculate_discount(self,expiry_date):
        expiry=date.fromisoformat(expiry_date)
        days=date.today()
        remaining=(expiry-days).days
        if remaining<=0:
            return 0
        elif remaining<3:
            return 40
        elif remaining<8:
            return 20
        elif remaining<15:
            return 10
        return 0
