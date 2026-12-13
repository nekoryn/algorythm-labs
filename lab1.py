def get_sides(prompt):
    while True:
        try:
            return [float(x) for x in input(prompt).split()]
        except ValueError:
            print("Ошибка входных данных.")


def get_cos(a, b, c, angle):
    '''
    Получает косинус угла по трем сторонам треугольника
    
    :param a: - Сторона a
    :param b: - Сторона b
    :param c: - Сторона c
    :param angle: Угол который нужно вычислить

    :returns: косинус угла angle
    '''
    match angle:
        case "a":
            return (b**2 + c**2 - a**2) / (2 * b * c)
        case "b":
            return (c**2 + a**2 - b**2) / (2 * c * a)
        case "c":
            return (a**2 + b**2 - c**2) / (2 * a * b)

def is_valid_triangle(sides):
    """Проверяет, является ли набор из трех чисел валидным треугольником."""
    if len(sides) != 3:
        return False
    if any(side <= 0 for side in sides):
        return False
    
    s = sorted(sides)
    if s[0] + s[1] <= s[2]:
        return False
        
    return True

def are_triangles_similar(a, b):
    '''
    Docstring для are_triangles_similar
    
    :param a: array сторон треугольника a
    :param b: array сторон треугольника b

    :returns: Да/нет и признак подобия если да. 
    '''

    if not is_valid_triangle(a) and not is_valid_triangle(b):
        return "Нет, оба треугольника не являются валидными"
    if not is_valid_triangle(a):
        return "Нет, первый треугольник не валидный"
    if not is_valid_triangle(b):
        return "Нет, второй треугольник не валидный"

    a.sort()
    b.sort()

    cosa = [
        round(get_cos(*a, "a"), 5), 
        round(get_cos(*a, "b"), 5), 
        round(get_cos(*a, "c"), 5)
        ]
    cosb = [get_cos(*b, "a"), get_cos(*b, "b"), get_cos(*b, "c")]

    k0 = round(a[0] / b[0], 5)
    k1 = round(a[1] / b[1], 5)
    k2 = round(a[2] / b[2], 5)

    match(cosa, cosb):
        case _ if(cosa[0] == cosb[0] and cosa[1] == cosb[1]) or (cosa[1] == cosb[1] and cosa[2] == cosb[2]) or (cosa[0] == cosb[0] and cosa[2] == cosb[2]):
            return("Да, по двум углам")
        case _ if(k0 == k1 and cosa[2] == cosb[2]) or (k1 == k2 and cosa[0] == cosb[0]) or (k0 == k2 and cosa[1] == cosb[1]):
            return("Да, по двум сторонам и углу между ними")
        case _ if(k0 == k1 == k2):
            return("Да, по трем сторонам")
        case _:
            return("Нет, не подобны")


a = get_sides("Введите стороны первого треугольника через пробел (float через точки): ")
b = get_sides("Введите стороны второго треугольника через пробел (float через точки): ")
result = are_triangles_similar(a, b)
print(result)