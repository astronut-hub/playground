import random

from context import PaymentContext
from strategy import IPaymentStrategy

class UPIPaymentStrategy(IPaymentStrategy):

    def __init__(self):
        self.__payment_strategy_type : str = "UPI"

    def pay(self,price : float) -> bool:
        probability : int = random.randint(0,1)

        if probability:
            print(f"Payment of {price} succeded via {self.__payment_strategy_type}")
            return True

        else:
            return False


class NetbankingPaymentStrategy(IPaymentStrategy):

    def __init__(self):
        self.__payment_strategy_type : str = "Netbanking"

    def pay(self,price : float) -> bool:
        probability : int = random.randint(0,1)

        if probability:
            print(f"Payment of {price} succeded via {self.__payment_strategy_type}")
            return True

        else:
            return False



class CardPaymentStrategy(IPaymentStrategy):

    def __init__(self):
        self.__payment_strategy_type : str = "Card"

    def pay(self,price : float) -> bool:
        probability : int = random.randint(0,1)

        if probability:
            print(f"Payment of {price} succeded via {self.__payment_strategy_type}")
            return True

        else:
            return False


def main() -> None:
    payment_context = PaymentContext(UPIPaymentStrategy(),81.90,"Anurag","Ayush")
    payment_context.process_payment()

    payment_context.set_strategy(CardPaymentStrategy())
    payment_context.process_payment()

    payment_context.set_strategy(NetbankingPaymentStrategy())
    payment_context.process_payment()

if __name__ == "__main__":
    main()