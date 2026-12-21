from state import IOrderState

class PendingState(IOrderState):
    def pay(self, order : Order) -> str:
        order.order_status = PaidState()
        return "Payment successfully received for your order."

    def ship(self, order: Order) -> str:
        return "Order cannot be shipped before payment."

    def cancel(self, order: Order) -> str:
        order.order_status = CancelledState()
        return "Order cancelled successfully."

class PaidState(IOrderState):
    def pay(self, order: Order) -> str:
        return "Payment is already done."

    def ship(self, order : Order) -> str:
        order.order_status = ShippedState()
        return "Your order is shipped."

    def cancel(self, order : Order) -> str:
        order.order_status = CancelledState()
        return "Order cancelled successfully."

class ShippedState(IOrderState):
    def pay(self, order: Order) -> str:
        return "Payment is already done."

    def ship(self, order: Order) -> str:
        return "Order is already shipped."

    def cancel(self, order : Order) -> str:
        order.order_status = CancelledState()
        return "Order cancelled successfully"

class CancelledState(IOrderState):
    def pay(self, order: Order) -> str:
        return "Order is cancelled."

    def ship(self, order: Order) -> str:
        return "Cannot ship, order is cancelled."

    def cancel(self, order: Order) -> str:
        return "Order already cancelled."

class Order:
    def __init__(self):
        self.order_status: IOrderState = PendingState()
    
    @property
    def status(self) -> str:
        return "Order Status: " + type(self.order_status).__name__.replace("State","")

    def process_payment(self) -> str:
        return self.order_status.pay(self)

    def process_shipment(self) -> str:
        return self.order_status.ship(self)

    def process_cancellation(self) -> str:
        return self.order_status.cancel(self)


def main() -> str:
    order: Order = Order()

    print(order.status)
    print(order.process_payment())
    print(order.status)
    print(order.process_shipment())
    print(order.status)
    print(order.process_cancellation())
    print(order.status)




if __name__ == "__main__":
    main()