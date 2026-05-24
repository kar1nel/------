def find_product(products, target):
    for i in range(len(products)):
        if products[i] == target:
            return i + 1

    return "Товар не знайдено"


products = ["Ноутбук", "Мишка", "Клавіатура", "Монітор"]

target = input("Введіть назву : ")

result = find_product(products, target)

print(result)