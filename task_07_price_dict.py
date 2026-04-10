# 1. Создать словарь с 5 материалами и ценами
price_list = {
    "Дерево": 2500,
    "Железо": 4500,
    "Железобетон": 2000,
    "Стекло": 3000,
    "Пластик": 1000
}
print("Исходный прайс-лист:", price_list)

# 2. Добавить 2 новых материала
price_list["Керамика"] = 2800
price_list["Сталь"] = 5300
print("\nПосле добавления двух материалов:", price_list)

# 3. Изменить цену одного (+10%) (например, у материала "Сталь")
old_price = price_list["Сталь"]
price_list["Сталь"] = round(old_price * 1.10, 2)  # +10%
print(f"\nИзменение цены 'Сталь': {old_price} → {price_list['Сталь']} (+10%)")

# 4. Удалить один материал (например, "Железо")
deleted = price_list.pop("Железо")
print(f"Удалён материал: 'Железо' (цена была {deleted})")

# 5. Рассчитать среднюю цену
prices = price_list.values()  # получаем все цены
average_price = round(sum(prices) / len(prices), 2)

# Вывод итоговой информации
print("\n=== Итоговый прайс-лист ===")
for material, price in price_list.items():
    print(f"{material}: {price} ₽")
print(f"\nСредняя цена материалов: {average_price} ₽")
print(f"Количество материалов в прайс-листе: {len(price_list)}")