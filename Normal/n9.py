import math

def cyclic_subgroup_in_Zm_additive(N: int) -> dict:
    m = 4 + (N % 5)

    tl = [9, 8, 7, 12, 14]
    t = tl[N % 5]
    
    # Элемент t mod m
    t = t % m
    
    # Генерируем циклическую подгруппу, порождённую t
    subgroup = []
    for i in range(m): # Начинаем с 0, потому что это нейтральный элемент, он обязательно должен быть
        element = (i * t) % m
        if element in subgroup:
            break
        subgroup.append(element)
    order = len(subgroup) # Порядок этой подгруппы
    
    # Находим все порождающие элементы подгруппы
    # В циклической группе порядка n, порождающими являются элементы, взаимно простые с n
    generators = []
    for element in subgroup:
        if element == 0:
            continue
        # Порядок элемента = порядок подгруппы / НОД(элемент, порядок подгруппы)
        element_order = order // math.gcd(element, order)
        if element_order == order:
            generators.append(element)
    
    result = {
        'subgroup': sorted(subgroup),
        'order': order,
        'generators': sorted(generators)
    }

    return result

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    result = cyclic_subgroup_in_Zm_additive(N)
    print(f"  Подгруппа: {result['subgroup']}")
    print(f"  Порядок: {result['order']}")
    print(f"  Порождающие: {result['generators']}")

    # Связь порядка подруппы с исходным t: m / НОД(m, t)