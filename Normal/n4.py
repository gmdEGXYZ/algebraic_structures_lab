import math
from typing import List, Dict

# Порядок элемента g в группе Z_m
def find_order_additive(g: int, m: int) -> int:
    if g == 0:
        return 1
    
    # Порядок g - это наименьшее d > 0 такое, что d·g сравнимо с 0 (mod m)
    # То есть m делит d·g
    # Порядок = m / НОД(g, m)
    return m // math.gcd(g, m)

# Количество взаимно простых с n
def euler_phi_function(n: int) -> int:
    if n == 1:
        return 1
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result

def elements_of_order_k_in_cyclic_group(N: int) -> Dict:
    k = 1 + (N % 7)
    m = 4 + (N % 5)

    # Будем использовать группу Z_m, потому что так проще
    
    # Элементы g, такие что k*g сравнимо с 0 (mod m)
    elements_g_k_e = []
    for g in range(m):
        if (k * g) % m == 0:
            elements_g_k_e.append(g)
    
    # Элементы порядка k
    # Порядок элемента g - это наименьшее d > 0 такое, что d·g сравнимо с 0 (mod m)
    elements_of_order_k = []
    for g in range(m):
        if g == 0:  # Порядок нейтральноо элемента - 1
            if k == 1:
                elements_of_order_k.append(g)
            continue
            
        # Находим порядок элемента g
        order = find_order_additive(g, m)
        if order == k:
            elements_of_order_k.append(g)
    
    return {
        'elements_g_k_e': elements_g_k_e,
        'elements_order_k': elements_of_order_k
    }

if __name__ == "__main__":
    for ISU in range(505090, 505111):
        N = ISU % 20
        ans = elements_of_order_k_in_cyclic_group(N)
        print("Элементы g, такие что g^k = e:", ans["elements_g_k_e"])
        print("Элементы порядка k:", ans["elements_order_k"])