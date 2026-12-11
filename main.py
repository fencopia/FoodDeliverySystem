from order import Order

orders: list[Order] = []


def add_order() -> None:
    """Жаңа тапсырысты енгізіп, тізімге қосады."""
    order_id = input("Тапсырыс ID: ").strip()
    if any(order.order_id == order_id for order in orders):
        print("Бұл ID бұрыннан тіркелген!")
        return

    customer_name = input("Клиенттің аты-жөні: ").strip()
    dish_name = input("Тағам атауы: ").strip()

    try:
        price = float(input("Бағасы (тг): "))
    except ValueError:
        print("Баға санмен енгізілуі тиіс!")
        return

    if price <= 0:
        print("Баға 0-ден үлкен болуы керек!")
        return

    new_order = Order(order_id, customer_name, dish_name, price)
    orders.append(new_order)
    print("Тапсырыс сәтті қабылданды!")


def show_orders() -> None:
    """Барлық тапсырыстар тізімін экранға шығарады."""
    if not orders:
        print("Тапсырыстар тізімі бос!")
        return

    for order in orders:
        print(order.display())


def search_order() -> None:
    """Тапсырысты ID бойынша іздейді."""
    order_id = input("Ізделетін тапсырыс ID енгізіңіз: ").strip()
    found = False

    for order in orders:
        if order.order_id == order_id:
            print(order.display())
            found = True
            break

    if not found:
        print("Мұндай ID бойынша тапсырыс табылмады!")


def calculate_total_revenue() -> None:
    """Барлық тапсырыстардың жалпы сомасын есептейді."""
    if not orders:
        print("Есептеу үшін тапсырыстар жоқ!")
        return

    total = sum(order.price for order in orders)
    print(f"Жалпы тапсырыстар сомасы: {total:.2f} тг")


def count_orders() -> None:
    """Белсенді тапсырыстар санын көрсетеді."""
    print(f"Барлық белсенді тапсырыстар саны: {len(orders)}")


def print_menu() -> None:
    """Басты мәзірді экранға шығарады."""
    print("\n===== ОНЛАЙН ТАҒАМ ЖЕТКІЗУ ЖҮЙЕСІ =====")
    print("1. Жаңа тапсырыс қосу")
    print("2. Барлық тапсырыстарды көрсету")
    print("3. Тапсырысты ID бойынша іздеу")
    print("4. Жалпы табыс сомасын есептеу")
    print("5. Тапсырыстар санын көрсету")
    print("0. Шығу")


def menu() -> None:
    """Пайдаланушы таңдауын өңдейтін негізгі цикл."""
    actions = {
        "1": add_order,
        "2": show_orders,
        "3": search_order,
        "4": calculate_total_revenue,
        "5": count_orders,
    }

    while True:
        print_menu()
        choice = input("Әрекетті таңдаңыз: ").strip()

        if choice == "0":
            print("Бағдарлама аяқталды.")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            print("Қате таңдау! Қайта енгізіңіз.")


if __name__ == "__main__":
    menu()# total revenue
# test
