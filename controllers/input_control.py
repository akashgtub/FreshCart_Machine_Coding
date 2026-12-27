from views.input import ProductView
from views.input import BatchView
class InputControl:
    def __init__(self):
        self.prod_view= ProductView()
        self.batch_view= BatchView()
    def input_controle(self,choice):
        if choice==1:
            self.prod_view.display()
        elif choice==2:
            self.batch_view.display()
        elif choice==3:



