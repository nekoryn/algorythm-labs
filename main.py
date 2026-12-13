from red_black_tree import RedBlackTree
from render import show


def main():
    tree = RedBlackTree()

    while True:
        print("\n--- Меню Красно-Чёрного Дерева ---")
        print("1. Создать дерево")
        print("2. Вставить элемент")
        print("3. Удалить элемент")
        print("4. Показать дерево")
        print("5. Выход")

        try:
            choice = input("Выберите действие: ")
        except (KeyboardInterrupt, EOFError):
            print("\nВыход.")
            break

        if choice == '1':
            try:
                keys = [int(x) for x in input(
                    "Введите ключи через пробел: ").split()]
            except ValueError:
                print("Ошибка: введите целые числа.")
                continue

            if not keys:
                print("Не введено ни одного ключа.")
                continue

            tree = RedBlackTree.build_unbalanced(keys)
            print("Несбалансированное дерево:")
            show(tree.root)

            tree.balance()
            print("Сбалансированное дерево:")
            show(tree.root)

        elif choice == '2':
            try:
                val = int(input("Введите число для вставки: "))
                tree.insert(val)
                print(f"Элемент {val} вставлен.")
                show(tree.root)
            except ValueError:
                print("Ошибка: введите целое число.")

        elif choice == '3':
            try:
                val = int(input("Введите число для удаления: "))
                if tree.delete(val):
                    print(f"Элемент {val} удалён.")
                    show(tree.root)
                else:
                    print(f"Элемент {val} не найден.")
            except ValueError:
                print("Ошибка: введите целое число.")

        elif choice == '4':
            show(tree.root)

        elif choice == '5':
            print("Выход.")
            break
        else:
            print("Неверный выбор.")


if __name__ == "__main__":
    main()
