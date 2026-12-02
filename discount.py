"""Калькулятор скидок.

Запрашивает цену товара и количество, рассчитывает сумму заказа
и применяет скидку в зависимости от суммы заказа:
  - до 100 руб.         — 0%
  - от 100 до 499.99    — 5%
  - от 500 до 999.99    — 10%
  - от 1000 и выше      — 15%
"""

THRESHOLD_LOW = 100
THRESHOLD_MEDIUM = 500
THRESHOLD_HIGH = 1000

DISCOUNT_NONE = 0
DISCOUNT_LOW = 5
DISCOUNT_MEDIUM = 10
DISCOUNT_HIGH = 15


def get_positive_number(prompt: str) -> float:
    """Запрашивает положительное число, повторяя ввод при ошибке."""
    while True:
        raw = input(prompt).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Ошибка: введите число.")
            continue
        if value <= 0:
            print("Ошибка: значение должно быть больше нуля.")
            continue
        return value


def get_discount_percent(order_sum: float) -> int:
    """Возвращает процент скидки в зависимости от суммы заказа."""
    if order_sum < THRESHOLD_LOW:
        return DISCOUNT_NONE
    if order_sum < THRESHOLD_MEDIUM:
        return DISCOUNT_LOW
    if order_sum < THRESHOLD_HIGH:
        return DISCOUNT_MEDIUM
    return DISCOUNT_HIGH


def main() -> None:
    """Точка входа программы."""
    price = get_positive_number("Введите цену: ")
    count = get_positive_number("Введите количество: ")

    order_sum = price * count
    discount_percent = get_discount_percent(order_sum)
    discount_amount = order_sum * discount_percent / 100
    final_sum = order_sum - discount_amount

    print(f"Сумма заказа: {order_sum:.2f}")
    print(f"Скидка: {discount_percent}% ({discount_amount:.2f})")
    print(f"Сумма со скидкой: {final_sum:.2f}")


if __name__ == "__main__":
    main() 
    