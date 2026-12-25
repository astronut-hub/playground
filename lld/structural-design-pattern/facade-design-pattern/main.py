from dataclasses import dataclass


# Subsystem services (internal microservices)
class AuthService:
    def verify_token(self, token: str) -> str:
        if not token.startswith("Bearer "):
            raise PermissionError("Invalid auth token")
        return "user_42"


class InventoryService:
    def reserve(self, user_id: str, items: list[str]) -> str:
        print(f"Reserving {items} for {user_id}")
        return "res_9001"


class PricingService:
    def calculate_total(self, items: list[str]) -> float:
        return 49.99 * len(items)


class PaymentService:
    def charge(self, user_id: str, amount: float) -> str:
        print(f"Charging ${amount:.2f} to {user_id}")
        return "txn_777"


class NotificationService:
    def send_receipt(self, user_id: str, order_id: str) -> None:
        print(f"Sending receipt for {order_id} to {user_id}")


@dataclass
class CheckoutResponse:
    order_id: str
    transaction_id: str
    total: float


# Facade / API Gateway: single entry point for clients
class StorefrontApiGateway:
    def __init__(self) -> None:
        self._auth_service = AuthService()
        self._inventory_service = InventoryService()
        self._pricing_service = PricingService()
        self._payment_service = PaymentService()
        self._notification_service = NotificationService()

    def checkout(self, token: str, items: list[str]) -> CheckoutResponse:
        user_id = self._auth_service.verify_token(token)
        reservation_id = self._inventory_service.reserve(user_id, items)
        total = self._pricing_service.calculate_total(items)
        txn_id = self._payment_service.charge(user_id, total)
        order_id = f"ord_{reservation_id}"
        self._notification_service.send_receipt(user_id, order_id)
        return CheckoutResponse(order_id=order_id, transaction_id=txn_id, total=total)


# Client: one request instead of 5 microservice hops
gateway = StorefrontApiGateway()
result = gateway.checkout("Bearer secret-token", ["sku_keyboard", "sku_mouse"])
print(result)
