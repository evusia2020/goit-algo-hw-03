def hanoi(n, source, auxiliary, target, rods):
    if n == 1:
        #Переміщуємо один диск
        disk = rods[source].pop()
        rods[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {rods}")
        return

    #Перемістити n-1 дисків на допоміжний стрижень
    hanoi(n - 1, source, target, auxiliary, rods)

    #Перемістити найбільший диск на цільовий стрижень
    disk = rods[source].pop()
    rods[target].append(disk)
    print(f"Перемістити диск з {source} на {target}: {disk}")
    print(f"Проміжний стан: {rods}")

    #Перемістити n-1 дисків з допоміжного на цільовий
    hanoi(n - 1, auxiliary, source, target, rods)


def main():
    n = int(input("Введіть кількість дисків: "))

    #Початковий стан стрижнів
    rods = {
        "A": list(range(n, 0, -1)),  # [n, ..., 2, 1]
        "B": [],
        "C": []
    }

    print(f"Початковий стан: {rods}")

    hanoi(n, "A", "B", "C", rods)

    print(f"Кінцевий стан: {rods}")


if __name__ == "__main__":
    main()