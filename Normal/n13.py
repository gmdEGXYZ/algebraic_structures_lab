# Расширенный алгоритм евклида для элементов F_mod[x]
def extended_gcd_poly(a, b, mod):
    if len(b) == 1 and b[0] == 0:  # Условие выхода
        return a, [1], [0]
    
    # Убираем ведущие нули
    a = normalize_poly(a)
    b = normalize_poly(b)
    
    if len(b) > len(a):
        return extended_gcd_poly(b, a, mod)
    
    x2, x1 = [1], [0]  # коэффициенты для u
    y2, y1 = [0], [1]  # коэффициенты для v
    
    while len(b) > 1 or (len(b) == 1 and b[0] != 0):
        # Делим a на b
        q, r = poly_division_full(a, b, mod)
        
        # Обновляем коэффициенты
        q_x1 = poly_multiply(q, x1, mod)
        q_y1 = poly_multiply(q, y1, mod)
        
        new_x = poly_subtract(x2, q_x1, mod) # new_x = x2 - q * x1
        new_y = poly_subtract(y2, q_y1, mod) # new_y = y2 - q * y1
        
        a, b = b, r
        x2, x1 = x1, new_x
        y2, y1 = y1, new_y
    
    gcd_poly = a
    return gcd_poly, x2, y2

# Удаление ведущих нулей
def normalize_poly(poly):
    i = len(poly) - 1
    while i > 0 and poly[i] == 0:
        i -= 1
    return poly[:i+1]

# Деление полиномов с остатком
def poly_division_full(a, b, mod):
    a = a.copy()
    b = normalize_poly(b)
    
    len_a, len_b = len(a), len(b)
    
    if len_a < len_b:
        return [0], a
    
    quotient = [0] * (len_a - len_b + 1)
    
    for i in range(len_a - len_b, -1, -1):
        if len(a) < i + len_b:
            continue
            
        # Коэффициент частного
        coef = (a[i + len_b - 1] * mod_inverse(b[-1], mod)) % mod
        quotient[i] = coef
        
        # Вычитаем coef * b * x^i из a
        for j in range(len_b):
            a[i + j] = (a[i + j] - coef * b[j]) % mod
    
    remainder = normalize_poly(a)
    return quotient, remainder

# Умножение полиномов
def poly_multiply(a, b, mod):
    result = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            result[i + j] = (result[i + j] + a[i] * b[j]) % mod
    return normalize_poly(result)

# Вычитание полиномов
def poly_subtract(a, b, mod):
    len_max = max(len(a), len(b))
    result = [0] * len_max
    for i in range(len_max):
        val_a = a[i] if i < len(a) else 0
        val_b = b[i] if i < len(b) else 0
        result[i] = (val_a - val_b) % mod
    return normalize_poly(result)

# Нахождение обратного элемента в поле F_mod
def mod_inverse(a, mod):
    for i in range(1, mod):
        if (a * i) % mod == 1:
            return i
    return 1

# Полином в строку по коэффициентам
def poly_to_str(poly):
    terms = []
    for i in range(len(poly)):
        if poly[i] != 0:
            if i == 0:
                terms.append(f"{poly[i]}")
            elif i == 1:
                terms.append(f"{poly[i]}x")
            else:
                terms.append(f"{poly[i]}x^{i}")
    return " + ".join(terms) if terms else "0"

# Поиск НОД(f, g) и линейного представления
def polynomial_gcd_representation(N: int) -> dict:
    mod = 11
    
    f = [(i + N) % mod for i in range(8)]
    g = [(i + N) % mod for i in range(4)]
    
    # Находим НОД и коэффициенты
    gcd_poly, u, v = extended_gcd_poly(f, g, mod)
    
    result = {
        'f': f,
        'g': g,
        'gcd': gcd_poly,
        'u': u,
        'v': v
    }

    return result

# Сложение полиномов
def poly_add(a, b, mod):
    len_max = max(len(a), len(b))
    result = [0] * len_max
    for i in range(len_max):
        val_a = a[i] if i < len(a) else 0
        val_b = b[i] if i < len(b) else 0
        result[i] = (val_a + val_b) % mod
    return normalize_poly(result)

# Пример использования
if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    ans = polynomial_gcd_representation(N)
    print(f"gcd(f,g) = {poly_to_str(ans['gcd'])}")
    print(f"gcd(f,g) = ({poly_to_str(ans["u"])})({poly_to_str(ans["f"])}) + ({poly_to_str(ans["g"])})({poly_to_str(ans["v"])})")