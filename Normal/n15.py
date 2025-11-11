# Генерация неприводимых полиномов степени d над F_q
def generate_irreducible_polynomials(q: int, d: int) -> list:
    if d <= 0: # На всякий случай
        return []
    
    # Генерируем все полиномы степени d над F_q
    all_polys = generate_all_polynomials(q, d)
    
    # Оставляем неприводимые
    irreducible = []
    for poly in all_polys:
        if is_irreducible(poly, q):
            irreducible.append(poly)
    
    return irreducible # Возвращает список списков коэффициентов

# Генерация полиномов степени d над F_q
def generate_all_polynomials(q: int, d: int) -> list:
    if d == 0:
        return [[c] for c in range(1, q)]  # Ненулевые константы
    
    polynomials = []
    
    # Рекурсивно генерируем полиномы
    def generate_recursive(current, depth):
        if depth == d:
            # Старший коэффициент должен быть ненулевым
            for a in range(1, q):
                polynomials.append(current + [a])
            return
        
        for a in range(q):
            generate_recursive(current + [a], depth + 1)
    
    generate_recursive([], 0)
    return polynomials

# Проверка приведимости полинома
def is_irreducible(poly: list, q: int) -> bool:
    # Полиномы степени 0 и 1 всегда неприводимы
    if len(poly) <= 2:
        return True
    
    # Проверяем еслть ли корни в F_q
    for x in range(q):
        if eval_poly(poly, x, q) == 0:
            return False
    
    # Проверяем разложение на множители меньших степеней
    n = len(poly) - 1  # степень полинома
    for k in range(1, n // 2 + 1):
        # Получаем все неприводимые полиномы степени k
        irreducible_k = generate_irreducible_polynomials(q, k)
        
        for factor in irreducible_k:
            if divides_poly(poly, factor, q):
                return False
    return True

# Вычисляет значение полинома, подставляя x
def eval_poly(poly: list, x: int, mod: int) -> int:
    result = 0
    for i, coeff in enumerate(poly):
        result = (result + coeff * pow(x, i, mod)) % mod
    return result

# Проверка делимости a на b (полиномы)
def divides_poly(a: list, b: list, mod: int) -> bool:
    if len(b) == 0 or (len(b) == 1 and b[0] == 0):
        return False
    
    _, remainder = poly_division(a, b, mod)
    return len(remainder) == 1 and remainder[0] == 0

# Деление полиномов с остатком
def poly_division(a: list, b: list, mod: int) -> tuple:
    a = a.copy()
    b = normalize_poly(b)
    
    if len(a) < len(b):
        return [0], a
    
    quotient = [0] * (len(a) - len(b) + 1)
    
    for i in range(len(a) - len(b), -1, -1):
        if len(a) < i + len(b):
            continue
            
        # Коэффициент частного
        coef = (a[i + len(b) - 1] * mod_inverse(b[-1], mod)) % mod
        quotient[i] = coef
        
        # Вычитаем coef * b * x^i из a
        for j in range(len(b)):
            a[i + j] = (a[i + j] - coef * b[j]) % mod
    
    remainder = normalize_poly(a)
    return quotient, remainder

# Удаление ведущих нуле в полиноме
def normalize_poly(poly: list) -> list:
    if not poly:
        return [0]
    i = len(poly) - 1
    while i > 0 and poly[i] == 0:
        i -= 1
    return poly[:i+1]

# Обратный элемент в F_mod
def mod_inverse(a: int, mod: int) -> int:
    for i in range(1, mod):
        if (a * i) % mod == 1:
            return i
    return 1

# Полином в строку
def poly_to_str(poly: list) -> str:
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

if __name__ == "__main__":
    for q in (2, 3, 5):
        for d in (2, 3, 4):
            irreducible_polys = generate_irreducible_polynomials(q, d)
            print(f"F_{q}, степень {d}: {len(irreducible_polys)} неприводимых полиномов:")
            for poly in irreducible_polys:
                print(f"  {poly_to_str(poly)}") # Красивый вывод
            print()