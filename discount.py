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

price = get_positive_float("Введите цену: ")
count = get_positive_float("Введите количество: ")

if price >= THRESHOLD_3:
    disc = DISCOUNT_3
elif price >= THRESHOLD_2:
    disc = DISCOUNT_2
elif price >= THRESHOLD_1:
    disc = DISCOUNT_1
else:
    disc = DISCOUNT_0

order_sum = price * count
final_sum = order_sum * (1 - disc / 100)
print(f"Сумма со скидкой: {final_sum:.2f}")
