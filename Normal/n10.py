import math

def isomorphism_of_cyclic_subgroup_Zm_star(N: int) -> dict:
    m = 4 + (N % 5)
    
    tl = [9, 8, 7, 12, 14]
    t = tl[N % 5]

    # Получаем d mod m
    t = t % m

    if math.gcd(t, m) != 1: # Если t не взаимно прост с m, то он не принадлежит Z_m^*
        return {
            'subgroup': [],
            'order': 0,
            'isomorphic_to': None
        }
    
    # Генерируем циклическую подгруппу, порождённую t
    subgroup = [1]
    current = t
    
    while current != 1:
        subgroup.append(current)
        current = (current * t) % m
        if len(subgroup) > m:  # Чтобы не улетело
            break
    
    order = len(subgroup)
    
    # Циклическая подгруппа порядка d изоморфна циклической подгруппе в S_d, порождённой циклом длины d
    isomorphic_to = f"C_{order} (циклическая подгруппа в S_{order})"
    
    return {
        'subgroup': sorted(subgroup),
        'order': order,
        'isomorphic_to': isomorphic_to
    }

# Пример использования
if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    result = isomorphism_of_cyclic_subgroup_Zm_star(N)
    print(f"  Подгруппа: {result['subgroup']}")
    print(f"  Порядок подгруппы: {result['order']}")
    print(f"  Изоморфна: {result['isomorphic_to']}")