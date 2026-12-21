from abc import ABC, abstractmethod

class Notifier(ABC):
    def __init__(self, notifer: str):
        self._notifier: str = notifer

    def notify(self, msg: str) -> None:
        print(f"Received via {self._notifier}: {msg}")

class EmailNotifier(Notifier):
    def __init__(self):
        super().__init__("email")

class SMSNotifier(Notifier):
    def __init__(self):
        super().__init__("sms")

class WhatsAppNotifier(Notifier):
    def __init__(self):
        super().__init__("whatsapp")


class NotifierFactory:

    _notifiers: dict[str, type[Notifier]] = {"email" : EmailNotifier, "sms" : SMSNotifier, "whatsapp" : WhatsAppNotifier}
    
    @classmethod
    def create_notifier(cls, ntfr: str) -> Notifier | None:
        return None if ntfr not in cls._notifiers else cls._notifiers[ntfr]()

#client
def main() -> None:
    notifier = NotifierFactory.create_notifier("sms")

    notifier.notify("Welcome to our app")

if __name__ == "__main__":
    main()
        
