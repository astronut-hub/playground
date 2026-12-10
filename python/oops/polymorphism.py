# Basic example of inheritance  in python
class User:
    def __init__(self, name: str, email: str):
        self._name = name
        self._email = email

    def read(self):
        print(f"{self._name} can read")

    def write(self):
        print(f"{self._name} can write")


class Admin(User):
    """
    1. super() let's you call the next available parent'S functionalities in the MRO (Method  Resolution Order).
        example -> super().__init__() , super().read() , etc will call the parent's constructor and read in inheritance order(MRO).
    
    2. A -> B (inherits A) -> D(B,C) (inherits B and C both)
         -> C (inherits A)
    
        now if we keep calling super from D the order will be -> D -> B -> C -> A
    
    3. If you want to specifically call a parent's functionality in the hierarchy explicitly , you can do so just by ex - User.__init__(), reather than going through the entire MRO chain.
    """

    def delete(self):
        print(f"{self._name} can delete")



# Making contracts with abstract classes (nominal contract)
from abc import ABC, abstractmethod

class PaymentGateway(ABC):
    def __init__(self, sender: str, receiver: str, amount: float):
        self._sender = sender
        self._receiver = receiver
        self._amount = float(amount) # convert into float if parameter is not in float

    @property
    @abstractmethod
    def gateway_name(self) -> str:
        pass
    
    @abstractmethod
    def pay(self) -> bool:
        pass

class StripePaymentGateway(PaymentGateway):

    @property
    def gateway_name(self):
        return "Stripe"

    def pay(self) -> bool:
        print(f"Payment processed for ${self._amount} to {self._receiver} through {self.gateway_name}.")
        return True

class RazorPaymentGateway(PaymentGateway):

    @property
    def gateway_name(self):
        return "Razor"

    def pay(self) -> bool:
        print(f"Payment processed for ${self._amount} to {self._receiver} through {self.gateway_name}.")
        return True



# Making contracts with Protocols (essenitally same as abstract classes contract but doesn't need to inherit from a base class, making it extremely useful in case of integrating 3rd party libraries and integrations)
from typing import Protocol

class Notification(Protocol):
    def notify(self) -> bool:
        pass

class EmailNotification:
    def notify(self) -> bool:
        print("Notified using email notification.")


class SMSNotification:
    def notify(self) -> bool:
        print("Notified using sms notification.")

class WhatsAppNotification:
    def notify(self) -> bool:
        print("NOtified using whatsapp notification.")


if __name__ == "__main__":
    admin = Admin(name = "Anurag", email = "anuragsamal123@gmail.com")

    admin.read()
    admin.write()
    admin.delete()


    stripe_payment_gateway = StripePaymentGateway("Anurag", "Akash", 120.21)
    razor_payment_gateway = RazorPaymentGateway("Akash", "Anurag", 61.50)

    stripe_payment_gateway.pay()
    razor_payment_gateway.pay()


    email_notification = EmailNotification()
    sms_notification = SMSNotification()
    whatsapp_notification = WhatsAppNotification()

    email_notification.notify()
    sms_notification.notify()
    whatsapp_notification.notify()