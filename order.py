class Order:
    """Онлайн тағам жеткізу жүйесіндегі тапсырысты сипаттайтын класс."""

    def __init__(
        self,
        order_id: str,
        customer_name: str,
        dish_name: str,
        price: float,
        status: str = "Дайындалуда",
    ) -> None:
        self.order_id = order_id
        self.customer_name = customer_name
        self.dish_name = dish_name
        self.price = price
        self.status = status

    def display(self) -> str:
        """Тапсырыс туралы ақпаратты форматталған жол түрінде қайтарады."""
        return (
            f"ID: {self.order_id} | Клиент: {self.customer_name} | "
            f"Тағам: {self.dish_name} | Бағасы: {self.price:.2f} тг | "
            f"Күйі: {self.status}"
        )