# Получение обратного элемента в поле F_mod
def mod_inverse(a, mod):
    for i in range(1, mod):
        if (a * i) % mod == 1:
            return i
    return 1

# Удаление ведущих нулей из полинома
def normalize_poly(poly):
    i = len(poly) - 1
    while i > 0 and poly[i] == 0:
        i -= 1
    return poly[:i+1]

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

# Деление полиновом с остатком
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

# Расширенный алгоритм Евклида для F_13[x]
def extended_gcd_poly(a, b, mod):
    if len(b) == 1 and b[0] == 0:
        return a, [1], [0]
    
    a = normalize_poly(a)
    b = normalize_poly(b)
    
    x2, x1 = [1], [0]
    y2, y1 = [0], [1]
    
    while len(b) > 1 or (len(b) == 1 and b[0] != 0):
        q, r = poly_division_full(a, b, mod)
        
        # new_x = x2 - q * x1
        q_x1 = poly_multiply(q, x1, mod)
        new_x = poly_subtract(x2, q_x1, mod)
        
        # new_y = y2 - q * y1  
        q_y1 = poly_multiply(q, y1, mod)
        new_y = poly_subtract(y2, q_y1, mod)
        
        a, b = b, r
        x2, x1 = x1, new_x
        y2, y1 = y1, new_y
    
    return a, x2, y2

# Полином из коэфициентов
def poly_to_str(poly: list[int]):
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

# Нахождение обратного полинома в F_13
def find_poly_inverse(N: int) -> list[int] | None: # Функция может вернуть None, что нужно указать в типизации
    mod = 13

    # Делаем f
    s0 = (0 + N) % 11
    s1 = (1 + N) % 11
    s2 = (2 + N) % 11
    f = [s0, s1, s2]
    
    # В g нет переменных коэфициентов, поэтому его можно сразу записать  в виде листа коэффициентов 
    g = [2, 6, 0, 1, 1, 0, 0, 0, 1]
    
    # Находим НОД(f, g) и коэффициенты линейного разложения НОД
    gcd_poly, u, _ = extended_gcd_poly(f, g, mod) # Но мы не берём v, потому что он не пригодится

    # Если НОД не 1, то обратного не существует
    if len(gcd_poly) != 1 or gcd_poly[0] != 1:
        return None
    
    # Обратный элемент - это u(x), возвращаем его
    return u

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    inverse = find_poly_inverse(N)
    print(f"f^(-1) mod g = {poly_to_str(inverse) if inverse != None else "[Не существует]"}")
    # Обратного элемента может не быть, если НОД(f, g) != 1