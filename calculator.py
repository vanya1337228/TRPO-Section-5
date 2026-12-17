def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def main():
    try:
        a = int(input("Первое число: "))
        b = int(input("Второе число: "))
    except ValueError:
        print("Ошибка: введите целые числа.")
        return

    operation = input("Операция (+ или *): ").strip()
    if operation == "+":
        print("Результат:", add(a, b))
    elif operation == "*":
        print("Результат:", multiply(a, b))
    else:
        print("Ошибка: выберите + или *.")


if __name__ == "__main__":
    main()
