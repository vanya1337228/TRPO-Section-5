def add(a, b):
    return a + b


def main():
    try:
        a = int(input("Первое число: "))
        b = int(input("Второе число: "))
    except ValueError:
        print("Ошибка: введите целые числа.")
        return

    print("Сумма:", add(a, b))


if __name__ == "__main__":
    main()
