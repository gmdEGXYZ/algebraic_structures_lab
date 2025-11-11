def polynomials_reduction(N: int) -> tuple[str, str]:
    # Полиномы хранятся как список коэффициентов
    coeffs1 = [(i + N) % 5 for i in range(5)] + [1]
    coeffs2 = [(i + N) % 9 for i in range(4)] + [1]
    
    # Проверяем, можно ли разложить полиномы и раскладываем, если можно
    result1 = analyze_f5(coeffs1) # Первый в F_5
    result2 = analyze_f9(coeffs2) # Второй в F_9
    
    return result1, result2

# Проверка на приводимость в F_5
def analyze_f5(coeffs):
    roots = []
    for x in range(5):
        if eval_poly(coeffs, x, 5) == 0:
            roots.append(x)
    
    if not roots:
        return f"f(x) = {poly_to_str(coeffs)} неприводим над F_5"
    
    # Разлагаем на множители
    factors = factorize_poly(coeffs, roots, 5)
    return f"f(x) = {poly_to_str(coeffs)} приводим: " + " * ".join(factors)

# Проверка на приводимость в F_9
def analyze_f9(coeffs):
    roots = []
    for x in range(9):
        if eval_poly(coeffs, x, 9) == 0:
            roots.append(x)
    
    if len(roots) != 0:
        return f"f(x) = {poly_to_str(coeffs)} приводим над F_9 (имеет корень в F_3)"
    else:
        return f"f(x) = {poly_to_str(coeffs)} неприводим над F_9"

# Вычисление значения полинома в точке x
def eval_poly(coeffs, x, mod):
    result = 0
    for i, coeff in enumerate(coeffs):
        result = (result + coeff * pow(x, i, mod)) % mod
    return result

# Получение записи полинома из коэффициентов
def poly_to_str(coeffs):
    terms = []
    for i in range(len(coeffs)-1, -1, -1):
        if coeffs[i] != 0:
            if i == 0:
                terms.append(f"{coeffs[i]}")
            elif i == 1:
                terms.append(f"{coeffs[i]}x")
            else:
                terms.append(f"{coeffs[i]}x^{i}")
    return " + ".join(terms) if terms else "0"

# Разложение полинома на множители в поле F_mod
def factorize_poly(coeffs, roots, mod):
    factors = []
    current_poly = coeffs.copy()
    
    for root in roots:
        # Делим на (x - root)
        quotient = poly_division(current_poly, root, mod)
        factors.append(f"(x - {root})")
        current_poly = quotient
    
    if len(current_poly) > 1 and current_poly[-1] != 0:  # Если остался нетривиальный полином
        factors.append(f"({poly_to_str(current_poly)})")
    
    return factors

# Деление полинома на (x - root) в поле F_mod
def poly_division(dividend, root, mod):
    # dividend = [a0, a1, a2, ..., an] (То есть список коэффициентов)
    
    n = len(dividend) - 1  # степень полинома
    quotient = [0] * n
    
    # Начинаем со старшего коэффициента
    quotient[n-1] = dividend[n] % mod
    
    # Используем схему Горнера
    for i in range(n-2, -1, -1):
        quotient[i] = (dividend[i+1] + quotient[i+1] * root) % mod
    
    return quotient # Список коэффициентов частного

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    result1, result2 = polynomials_reduction(N)
    print(result1)
    print(result2)