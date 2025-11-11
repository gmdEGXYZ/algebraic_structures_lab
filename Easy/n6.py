import time
from typing import List
from sympy import totient

def _gcd(a: int, b: int) -> int:
    while not (a == 0 or b == 0):
        a, b = max(a, b), min(a, b)
        a %= b
    return a + b

def euler_phi_direct(number: int) -> int:
    if number <= 0:
        return 0
    if number == 1:
        return 1
    
    result = 0
    for k in range(1, number + 1):
        if _gcd(number, k) == 1:
            result += 1
    
    return result

def _is_prime(number: int) -> bool:

    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    
    for i in range(3, int(number**0.5) + 1, 2):
        if number % i == 0:
            return False
    return True

def euler_phi_factor(number: int) -> int:
    from sympy import factorint

    if _is_prime(number):
        return number - 1

    result = number
    for prime_divider in factorint(number).keys():
        result *= 1 / prime_divider

    return result

def compare_euler_phi_methods(test_values: List[int]) -> dict:

    results: dict = {
        "direct": list(),
        "factor": list(),
        "sympy": list()
    }

    for value in test_values:

        # direct
        start_time = time.perf_counter()
        euler_phi_direct(value)
        end_time = time.perf_counter()
        results["direct"].append(end_time - start_time)

        # factor
        start_time = time.perf_counter()
        euler_phi_factor(value)
        end_time = time.perf_counter()
        results["factor"].append(end_time - start_time)

        # sympy
        start_time = time.perf_counter()
        totient(value)
        end_time = time.perf_counter()
        results["sympy"].append(end_time - start_time)

    return results

def normalize_ratio(a, b, c): # Для наглядного сравнения времени
    numbers = [a, b, c]
    max_value = max(numbers)
    
    if max_value == 0:
        return [0, 0, 0]
    
    normalized = [x / max_value for x in numbers]
    return normalized

if __name__ == "__main__":
    performance_test_cases = [ # Специальные тесты от DeepSeek
    # Маленькие числа
    1, 2, 5, 10, 20, 50,
    
    # Средние числа
    100, 200, 500, 1000,
    
    # Большие числа
    5000, 10000, 50000, 100000,
    
    # Числа с особыми свойствами
    2**10,      # 1024 - степень двойки
    3**6,       # 729 - степень тройки
    2**4 * 3**3 * 5**2,  # 10800
    2310,       # 2×3×5×7×11 - произведение первых простых
    30030,      # 2×3×5×7×11×13
    
    # Простые числа (должны давать n-1)
    17, 19, 23, 29, 31, 37, 41, 43, 47,
    
    # Числа Мерсенна
    127,        # 2⁷ - 1 (простое)
    
    # Числа с многими множителями
    60, 120, 180, 240, 360, 720,
]
    results = compare_euler_phi_methods(performance_test_cases)

    for i in range(len(performance_test_cases)):
        print(f"\n===== phi({performance_test_cases[i]}) =====")
        normalized = normalize_ratio(results["direct"][i], results["factor"][i], results["sympy"][i])
        normalized_pointer = 0
        for key in results.keys():
            print(f" {key:<6}: {results[key][i]:<25} | {normalized[normalized_pointer]}")
            normalized_pointer += 1