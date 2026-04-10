# 1. Запрос температуры в градусах Цельсия
celsius = float(input("Введите температуру в °C: "))

# 2. Для перевода в Фаренгейты используется формула: F = C * 9/5 + 32
fahrenheit = celsius * 9/5 + 32

# 3. Определение состояния
if celsius <= 0:
    state = "Лёд"
elif celsius < 100:   # от 1 до 99 °C
    state = "Жидкость"
else:                 # 100 °C и выше
    state = "Пар"


print(f"{celsius} °C = {fahrenheit:.2f} °F, состояние: {state}")