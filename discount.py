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

if price >= 1000:
    disc = 15
if price >= 500 and price < 1000:
    disc = 10
if price >= 100 and price < 500:
    disc = 5
if price < 100:
    disc = 0
total = int(price) * int(count)
total2 = total - total * disc / 100
print("Сумма со скидкой:", total2)
