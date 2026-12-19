from observable import Message
from observer import INotification

class SMSNotification(INotification):
    def __init__(self):
        self.__notification_type = "SMS"

    def notify(self,msg : str):
        print(f"Message : {msg}")
        print(f"Notified by {self.__notification_type}")

class EmailNotification(INotification):
    def __init__(self):
        self.__notification_type = "Email"

    def notify(self,msg : str):
        print(f"Message : {msg}")
        print(f"Notified by {self.__notification_type}")

class WhatsAppNotification(INotification):
    def __init__(self):
        self.__notification_type = "WhatsApp"

    def notify(self,msg : str):
        print(f"Message : {msg}")
        print(f"Notified by {self.__notification_type}")

class PushNotification(INotification):
    def __init__(self):
        self.__notification_type = "Push"

    def notify(self,msg : str):
        print(f"Message : {msg}")
        print(f"Notified by {self.__notification_type}")


def main() -> None:
    
    message = Message("Hey, How are you doing ?")

    message.add_observer(SMSNotification())
    message.add_observer(EmailNotification())
    message.add_observer(WhatsAppNotification())
    message.add_observer(PushNotification())

    message.notify_observers()
    

if __name__ == "__main__":
    main()