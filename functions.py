import math


def calculate_radius(r):
    '''
    Принимает число r формата int или float, возвращает длину окружности
    :param r: Число r либо int либо float
    :type r: int or float
    :returns: Длина окружности
    :rtype: int or float
    :raises TypeError: Если радиус имеет не тот тип
    :raises ValueError: Если радиус меньше либо равен 0
    '''
    if type(r) == int or type(r) == float:
        pass
    else:
        raise TypeError("Радиус должен быть целым или вещественным числом")
    if r <= 0:
        raise ValueError("Радиус должен быть больше 0")
    return 2 * math.pi * r


from datetime import datetime


def days_between_dates(date1_str, date2_str):
    '''
    Принимает две даты в формате строк, возвращает количество дней между ними
    :param date1_str: Первая дата в формате 'ГГГГ-ММ-ДД'
    :type date1_str: str
    :param date2_str: Вторая дата в формате 'ГГГГ-ММ-ДД'
    :type date2_str: str
    :returns: Абсолютное количество дней между датами
    :rtype: int
    :raises ValueError: Если даты имеют неверный формат или даты одинаковые
    '''
    if type(date1_str) == str and type(date2_str) == str:
        pass
    else:
        raise TypeError("Даты должны быть строками")
    try:
        date1 = datetime.strptime(date1_str, '%Y-%m-%d')
        date2 = datetime.strptime(date2_str, '%Y-%m-%d')
    except ValueError:
        raise ValueError("Даты должны быть в формате 'ГГГГ-ММ-ДД' (например: '2024-01-15')")

    if date1 == date2:
        raise ValueError("Даты не должны быть одинаковыми")

    delta = abs((date2 - date1).days)
    return delta


def calculate_discount(price, discount_percent):
    '''
    Рассчитывает цену со скидкой
    :param price: Исходная цена
    :type price: int or float
    :param discount_percent: Процент скидки
    :type discount_percent: int or float
    :returns: Цена со скидкой
    :rtype: float
    :raises TypeError: Если параметры не числа
    :raises ValueError: Если параметры вне диапазона
    '''
    if (type(price) == int or type(price) == float) and (
            type(discount_percent) == int or type(discount_percent) == float):
        pass
    else:
        raise TypeError("Цена и скидка должны быть числами")
    if price <= 0:
        raise ValueError("Цена должна быть больше 0")
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Скидка должна быть от 0 до 100%")

    return price * (1 - discount_percent / 100)
