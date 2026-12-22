def convert_temperature(value, mode):
    if mode == "1":
        return value * 9 / 5 + 32, "F"
    elif mode == "2":
        return (value - 32) * 5 / 9, "C"
    elif mode == "3":
        return value + 273.15, "K"
    else:
        raise ValueError("Неизвестный режим")


while True:
    print("\nКонвертер температуры")
    print("1 - Цельсий в Фаренгейт")
    print("2 - Фаренгейт в Цельсий")
    print("3 - Цельсий в Кельвин")
    print("0 - Выход")

    mode = input("Выберите режим: ")

    if mode == "0":
        break

    if mode not in ("1", "2", "3"):
        print("Неверный режим")
        continue

    try:
        value = float(input("Введите температуру: "))
        result, unit = convert_temperature(value, mode)
        print(f"Результат: {result:.2f} {unit}")
    except ValueError:
        print("Введите корректное число")
