from views.input import ProductView
from views.input import BatchView
from views.input import OrderView
from views.input import CancelOrder
from views.stock_report import StockReport
class InputControl:
    def __init__(self):
        self.prod_view= ProductView()
        self.batch_view= BatchView()
        self.order_view= OrderView()
        self.stock_report= StockReport()
        self.cancel=CancelOrder()
    def input_controle(self,choice):
        if choice==1:
            self.prod_view.display()
        elif choice==2:
            self.batch_view.display()
        elif choice==3:
            self.order_view.display()
        elif choice==4:
            pass
        elif choice==5:
            self.cancel.display()
        elif choice==6:
            self.stock_report.display()




