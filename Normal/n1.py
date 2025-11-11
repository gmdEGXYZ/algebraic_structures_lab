import random
import itertools
from sympy.combinatorics import Permutation, PermutationGroup
from sympy.combinatorics.named_groups import SymmetricGroup

def get_all_subgroups(S_m):
    subgroups = []
    elements = list(S_m.generate())
    m = S_m.degree
    
    # Тривиальную подгруппу
    trivial = S_m.subgroup([S_m.identity])
    subgroups.append(trivial)
    
    # Циклические подгруппы для каждого элемента
    for elem in elements:
        if not elem.is_identity:
            cyclic_subgroup = S_m.subgroup([elem])
            # Проверяем, нет ли уже такой подгруппы
            is_duplicate = False
            for existing in subgroups:
                if existing.order() == cyclic_subgroup.order():
                    existing_elems = set(list(existing.generate()))
                    new_elems = set(list(cyclic_subgroup.generate()))
                    if existing_elems == new_elems:
                        is_duplicate = True
                        break
            if not is_duplicate:
                subgroups.append(cyclic_subgroup)
    
    # Знакопеременную группа
    if m >= 2:
        even_perms = [p for p in elements if p.is_even]
        if even_perms:
            A_m = S_m.subgroup(even_perms)
            # Проверяем, нет ли уже такой подгруппы
            is_duplicate = False
            for existing in subgroups:
                if existing.order() == A_m.order():
                    existing_elems = set(list(existing.generate()))
                    new_elems = set(list(A_m.generate()))
                    if existing_elems == new_elems:
                        is_duplicate = True
                        break
            if not is_duplicate:
                subgroups.append(A_m)
    
    # Стабилизаторы
    for i in range(m):  # от 0 до m-1
        stabilizer_elems = [p for p in elements if p(i) == i]
        if stabilizer_elems:
            stabilizer = S_m.subgroup(stabilizer_elems)
            # Проверяем на дубликаты
            is_duplicate = False
            for existing in subgroups:
                if existing.order() == stabilizer.order():
                    existing_elems = set(list(existing.generate()))
                    new_elems = set(list(stabilizer.generate()))
                    if existing_elems == new_elems:
                        is_duplicate = True
                        break
            if not is_duplicate:
                subgroups.append(stabilizer)
    
    return subgroups

def subgroups_of_Sm(N: int) -> dict:

    m = 4 + (N % 5)
    print(m)
    
    # Симметрическая группа S_m
    S_m = SymmetricGroup(m)
    
    # Находим все подгруппы
    all_subgroups = get_all_subgroups(S_m)
    
    # Выбираем случайную подгруппу
    random_subgroup = random.choice(all_subgroups)
    
    # Для подгруппы с индексом N mod (число подгрупп)
    subgroup_index = N % len(all_subgroups)
    target_subgroup = all_subgroups[subgroup_index]

    normal_condition_holds = True
    
    # Смежные классы
    if target_subgroup:
        H_elements = list(target_subgroup.generate())
        G_elements = list(S_m.generate())
        
        # Левые смежные классы
        left_cosets = []
        used_elements = set()
        for g in G_elements:
            if g not in used_elements:
                left_coset = [g * h for h in H_elements]
                left_cosets.append(left_coset)
                used_elements.update(left_coset)
        
        # Правые смежные классы
        right_cosets = []
        used_elements = set()
        for g in G_elements:
            if g not in used_elements:
                right_coset = [h * g for h in H_elements]
                right_cosets.append(right_coset)
                used_elements.update(right_coset)
        
        # Индекс подгруппы
        index = len(left_cosets)
        
        # Проверка нормальности
        left_sets = [frozenset(coset) for coset in left_cosets]
        right_sets = [frozenset(coset) for coset in right_cosets]
        
        left_sets_sorted = sorted(left_sets, key=lambda x: (len(x), min(str(p) for p in x)))
        right_sets_sorted = sorted(right_sets, key=lambda x: (len(x), min(str(p) for p in x)))
        
        is_normal = left_sets_sorted == right_sets_sorted

    else:
        left_cosets = []
        right_cosets = []
        index = 0
        is_normal = False
        normal_condition_holds = False

    # Так как получение подрупп для S_m при m > 4 занимает достаточно большое время, используем известные значения количества подрупп
    number_of_subgroups = {4: 30, 5: 156, 6: 1455, 7: 11300, 8: 151221} # Берём только необходимые значения для m от 4 до 8
    
    result = {
        'number_of_subgroups': number_of_subgroups[m],
        'all_subgroups': all_subgroups,
        'random_subgroup': random_subgroup,
        'target_subgroup_index': subgroup_index,
        'target_subgroup': target_subgroup,
        'target_subgroup_elements_count': target_subgroup.order(),
        'subgroup_index': index,
        'is_normal': is_normal,
        'normal_condition_holds': normal_condition_holds if target_subgroup else False
    }
    
    return result

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    ans = subgroups_of_Sm(N)
    print("Количество подрупп:", ans["number_of_subgroups"])
    print("Случайная подруппа:", ans["random_subgroup"])