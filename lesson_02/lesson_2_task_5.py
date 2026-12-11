# Задание 5. Месяц - сезон

def month_to_season(month):
    # Зима: декабрь (12), январь (1), февраль (2)
    if month in [12, 1, 2]:
        return "Зима"

    elif month in [3, 4, 5]:
        return "Весна"

    elif month in [6, 7, 8]:
        return "Лето"

    elif month in [9, 10, 11]:
        return "Осень"

    # Защита от некорректного ввода
    else:
        return "Неверный номер месяца"


# Вызов функции и вывод результата
season = month_to_season(2)
print(season)
