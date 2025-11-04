
class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def apply_discount(self, percentage: float) -> float:
        if percentage < 0 or percentage > 100:
            raise ValueError("Invalid discount percentage")
        discount = self.price * (percentage / 100)
        return self.price - discount
