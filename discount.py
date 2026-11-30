# Константы (выносим магические числа)
THRESHOLD_1 = 100
THRESHOLD_2 = 500
THRESHOLD_3 = 1000
DISCOUNT_0 = 0
DISCOUNT_1 = 5
DISCOUNT_2 = 10
DISCOUNT_3 = 15

def get_positive_float(prompt):
    """Запрашивает у пользователя положительное число с проверкой."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Ошибка: значение должно быть положительным.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите число.")

def calculate_discount(order_sum):
    """Возвращает процент скидки в зависимости от суммы заказа."""
    if order_sum < THRESHOLD_1:
        return DISCOUNT_0
    elif order_sum < THRESHOLD_2:
        return DISCOUNT_1
    elif order_sum < THRESHOLD_3:
        return DISCOUNT_2
    else:
        return DISCOUNT_3

def main():
    """Основная логика программы «Калькулятор скидок»."""
    price = get_positive_float("Введите цену: ")
    count = get_positive_float("Введите количество: ")
    
    order_sum = price * count
    discount_percent = calculate_discount(order_sum)
    final_sum = order_sum * (1 - discount_percent / 100)
    
    print(f"Сумма со скидкой: {final_sum:.2f}")

if __name__ == "__main__":
    main()
