from abc import ABC, abstractmethod

class Logger:
    def log_message(self, message: str):
        print(f"[LOG]: {message}")


class DeliveryService(ABC):
    @property
    @abstractmethod
    def courier_tariff(self) -> float:
        pass

    @abstractmethod
    def calculate_cost(self, weight: float) -> float:
        pass

    @abstractmethod
    def get_delivery_time(self) -> int:
        pass

    def print_service_info(self):
        print(f"Delivery Service Provider. Current Variant: 18")


class StandardDelivery(DeliveryService):
    @property
    def courier_tariff(self) -> float:
        return 18.0

    def calculate_cost(self, weight: float) -> float:
        return round(weight * self.courier_tariff, 2)

    def get_delivery_time(self) -> int:
        return 5


class ExpressDelivery(DeliveryService):
    @property
    def courier_tariff(self) -> float:
        return 50.0

    def calculate_cost(self, weight: float) -> float:
        return round((weight * self.courier_tariff) + 18.0, 2)

    def get_delivery_time(self) -> int:
        return 1


class Order:
    def __init__(self, order_id: int, weight: float, delivery_service: DeliveryService):
        self.order_id = order_id
        self.weight = weight
        self._service = delivery_service
        self._logger = Logger()

    def process_order(self):
        self._logger.log_message(f"Processing Order #{self.order_id}...")
        cost = self._service.calculate_cost(self.weight)
        days = self._service.get_delivery_time()
        self._logger.log_message(f"Delivery Cost: {cost} UAH, Estimated Time: {days} days.")


def main():
    print("--- Abstract Classes & Composition (Variant 18) ---\n")

    print("1. Attempting to instantiate the Abstract Base Class:")
    try:
        abstract_obj = DeliveryService()
    except TypeError as e:
        print(f"Intercepted expected TypeError: {e}\n")

    print("2. Polymorphic Calls with Concrete Subclasses:")
    standard_service = StandardDelivery()
    express_service = ExpressDelivery()

    services = [standard_service, express_service]
    for s in services:
        s.print_service_info()
        print(f" Tariff: {s.courier_tariff} UAH/kg, Days: {s.get_delivery_time()}")
    print()

    print("3. Composition and Responsibility Delegation in Action:")
    order1 = Order(order_id=1018, weight=10.5, delivery_service=standard_service)
    order1.process_order()
    print()

    order2 = Order(order_id=2018, weight=10.5, delivery_service=express_service)
    order2.process_order()


if __name__ == "__main__":
    main()

