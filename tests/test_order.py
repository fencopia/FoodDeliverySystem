import unittest

from order import Order


class TestOrder(unittest.TestCase):
    """Order класына арналған модульдік тестілер."""

    def test_order_creation(self) -> None:
        order = Order("201", "Диас", "Палау", 2500.0)
        self.assertEqual(order.order_id, "201")
        self.assertEqual(order.customer_name, "Диас")
        self.assertEqual(order.dish_name, "Палау")
        self.assertEqual(order.price, 2500.0)
        self.assertEqual(order.status, "Дайындалуда")

    def test_order_display(self) -> None:
        order = Order("202", "Аружан", "Манты", 2200.0, "Жеткізілді")
        result = order.display()
        self.assertIn("Аружан", result)
        self.assertIn("Манты", result)
        self.assertIn("2200.00 тг", result)
        self.assertIn("Жеткізілді", result)


if __name__ == "__main__":
    unittest.main()