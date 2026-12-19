from strategy import IPaymentStrategy

class PaymentContext:
    def __init__(self, payment_strategy : IPaymentStrategy, price : float, sender : str, receiver : str) -> None:
        self.__payment_strategy : IPaymentStrategy = payment_strategy
        self.__price : float = price
        self.__sender : str = sender
        self.__receiver : str = receiver


    def set_strategy(self, payment_strategy : IPaymentStrategy) -> None:
        self.__payment_strategy = payment_strategy

    def process_payment(self) -> None:
        
        print(f"Transaction initiated to pay {self.__price} from {self.__sender} to {self.__receiver}")
        
        if self.__payment_strategy.pay(self.__price):
            print("Transaction completed successfully")

        else:
            print("Something went wrong")