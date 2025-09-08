def calculator():
    print("Простой калькулятор")
    print("Доступные операции: +  -  *  /")
    print("Введите 'exit' чтобы выйти")

    while True:
        expression = input("\nВведите выражение (например 5 * 3): ")

        if expression.lower() == "exit":
            print("Выход из калькулятора.")
            break

        try:
            # Разбиваем строку на части
            parts = expression.split()
            if len(parts) != 3:
                raise ValueError("Формат: число оператор число")

            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 == 0:
                    raise ZeroDivisionError("Деление на ноль запрещено")
                result = num1 / num2
            else:
                raise ValueError("Неизвестный оператор")

            print(f"Результат: {result}")

        except Exception as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    calculator()
