from repositories.main_repository import Repositary
from controllers.input_control import InputControl
class Start:
    def start(self):
        repo=Repositary()
        self.input_control=InputControl()
        while True:
            print("----------WELCOME TO AKASH FRESHCART----------")
            print("1.Add Product")
            print("2.Receive Stock")
            print("3.Place Order")
            print("4.Pack Order")
            print("5.Cancel Order")
            print("6.Stock Report")
            print("7.Exit")
            choice = input("Choose: ").strip()
            if choice=="7":
                print("Have A Nice Day By Akash T")
                break
            self.input_control.input_controle(int(choice))




