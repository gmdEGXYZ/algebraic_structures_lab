import math
from itertools import combinations

# Все подгруппы мультипликативной группы
def find_all_subgroups(elements, modulus):
    subgroups = []
    
    # Тривиальная подгруппа
    subgroups.append([1])
    
    # Находим все циклические подгруппы, порожденные одним элементом
    for element in elements:
        if element == 1:
            continue
            
        cyclic_subgroup = generate_cyclic_subgroup(element, modulus)
        
        # Проверяем, не добавили ли мы уже эту подгруппу
        if not any(set(cyclic_subgroup) == set(subgroup) for subgroup in subgroups):
            subgroups.append(cyclic_subgroup)
    
    # Находим подгруппы, порожденные несколькими элементами
    for r in range(2, len(elements)):
        for comb in combinations([e for e in elements if e != 1], r):
            generated_subgroup = generate_subgroup(comb, modulus)
            
            # Проверяем, является ли это подгруппой и не добавлена ли
            if (is_subgroup(generated_subgroup, modulus) and 
                not any(set(generated_subgroup) == set(existing) for existing in subgroups)):
                subgroups.append(generated_subgroup)
    
    # Добавляем группу, если её ещ нет
    if elements not in subgroups:
        subgroups.append(elements)
    
    return subgroups

# Генерация циклической подруппы, порождённой генератором
def generate_cyclic_subgroup(generator, modulus):
    subgroup = [1]
    current = generator
    
    while current != 1:
        subgroup.append(current)
        current = (current * generator) % modulus
        
        if len(subgroup) > modulus:
            break
    
    return sorted(subgroup)

# Генерация подруппы, порождённой множеством генераторов
def generate_subgroup(generators, modulus):
    if not generators:
        return [1]
    
    subgroup = [1]
    queue = list(generators)
    
    while queue:
        element = queue.pop(0)
        if element not in subgroup:
            subgroup.append(element)
            
            # Добавляем произведения нового элемента со всеми элементами подгруппы
            for existing in subgroup[:]: # Используем срез, чтобы скопировать список, потому что основной список нельзя менять во время цикла
                new_elem = (existing * element) % modulus
                if new_elem not in subgroup and new_elem not in queue:
                    queue.append(new_elem)
    
    return sorted(subgroup)

# Проверяем, является ли множество подгруппой
def is_subgroup(elements, modulus):
    if 1 not in elements:
        return False
    
    # Проверка замкнутости относительно умножения
    for a in elements:
        for b in elements:
            product = (a * b) % modulus
            if product not in elements:
                return False
    
    # Проверяем, есть ли обратные элементы
    for a in elements:
        inverse_exists = False
        for b in elements:
            if (a * b) % modulus == 1:
                inverse_exists = True
                break
        if not inverse_exists:
            return False
    
    return True

def subgroups_of_Zm_star(N: int) -> list:
    m = 4 + (N % 5)
    
    Zm_star = [a for a in range(1, m) if math.gcd(a, m) == 1] # Мультипликативная группа Z_m^*
    
    # Находим все подгруппы
    subgroups = find_all_subgroups(Zm_star, m)
    
    # Сортируем подгруппы по размеру
    subgroups.sort(key=len)
    
    return subgroups

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    subgroups = subgroups_of_Zm_star(N)
    print("Подгруппы:", subgroups)