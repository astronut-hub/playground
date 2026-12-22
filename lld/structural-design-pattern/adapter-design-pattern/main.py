from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, recipient: str, message: str) -> bool:
        pass

class EmailNotifier(Notifier):
    def send(self, recipient: str, message: str) -> bool:
        print(f"[Email] To {recipient}: {message}")
        return True


class ThirdPartySMSClient:
    def dispatch_sms(self, phone_number: str, body: str) -> dict[str, object]:
        print(f"[TwilioLikeSDK] SMS -> {phone_number}: {body}")
        return {"ok": True, "provider_id": "msg_987"}


class SMSNotifierAdapter(Notifier):
    def __init__(self, client: ThirdPartySMSClient) -> None:
        self._client = client

    def send(self, recipient: str, message: str) -> bool:
        result = self._client.dispatch_sms(phone_number=recipient, body=message)
        return bool(result.get("ok"))


def alert_user(notifier: Notifier, recipient: str, text: str) -> None:
    sent = notifier.send(recipient, text)
    print("Delivered" if sent else "Failed")


def main() -> None:
    email = EmailNotifier()
    sms = SMSNotifierAdapter(ThirdPartySMSClient())

    alert_user(email, "alice@example.com", "Build passed.")
    alert_user(sms, "+919876543210", "OTP is 482910.")


if __name__ == "__main__":
    main()
