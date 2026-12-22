from abc import ABC, abstractmethod


# 1. Component
class Pizza(ABC):
    @abstractmethod
    def description(self) -> str:
        pass

    @abstractmethod
    def cost(self) -> float:
        pass


# 2. Concrete Component
class MargheritaPizza(Pizza):
    def description(self) -> str:
        return "Margherita Pizza"

    def cost(self) -> float:
        return 199.0


# 3. Base Decorator (same interface + wraps a Pizza)
class ToppingDecorator(Pizza):
    def __init__(self, pizza: Pizza) -> None:
        self._pizza = pizza

    def description(self) -> str:
        return self._pizza.description()

    def cost(self) -> float:
        return self._pizza.cost()


# 4. Concrete Decorators
class CheeseTopping(ToppingDecorator):
    def description(self) -> str:
        return f"{self._pizza.description()} + Extra Cheese"

    def cost(self) -> float:
        return self._pizza.cost() + 50.0


class OlivesTopping(ToppingDecorator):
    def description(self) -> str:
        return f"{self._pizza.description()} + Olives"

    def cost(self) -> float:
        return self._pizza.cost() + 35.0


class JalapenoTopping(ToppingDecorator):
    def description(self) -> str:
        return f"{self._pizza.description()} + Jalapeno"

    def cost(self) -> float:
        return self._pizza.cost() + 40.0


def main() -> None:
    pizza: Pizza = MargheritaPizza()
    pizza = CheeseTopping(pizza)
    pizza = OlivesTopping(pizza)
    pizza = JalapenoTopping(pizza)

    print(pizza.description())
    print(f"Total: ₹{pizza.cost():.2f}")


if __name__ == "__main__":
    main()
