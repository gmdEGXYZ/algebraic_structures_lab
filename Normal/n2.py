from sympy.combinatorics.named_groups import SymmetricGroup

def element_powers_in_Sm(N: int) -> dict:

    m = 4 + (N % 5)
    n_1 = N % 6
    n_2 = (N + 1) % 6
    n_3 = (N + 2) % 6
    
    # Симметрическая группа S_m
    S_m = SymmetricGroup(m)
    group_order = S_m.order()
    all_elements = list(S_m.generate()) # Список элементов группы
    
    g_index = N % group_order
    g = all_elements[g_index]
    
    # Степени элемента g
    g_n1 = g ** n_1 if n_1 != 0 else S_m.identity
    g_n2 = g ** n_2 if n_2 != 0 else S_m.identity
    g_n3 = g ** n_3 if n_3 != 0 else S_m.identity
    
    # Порядки элементов g^(n_i)
    order_g_n1 = g_n1.order() if n_1 != 0 else 1
    order_g_n2 = g_n2.order() if n_2 != 0 else 1
    order_g_n3 = g_n3.order() if n_3 != 0 else 1
    
    result = {
        'g_n1_order': order_g_n1,
        'subgroup_n1_order': order_g_n1, # Так как порядки циклических подгрупп равны порядкам порождающих элементов, дублируем
        
        'g_n2_order': order_g_n2,
        'subgroup_n2_order': order_g_n2,
        
        'g_n3_order': order_g_n3,
        'subgroup_n3_order': order_g_n3,
    }
    
    return result

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20

    ans = element_powers_in_Sm(N)
    print("Порядки элементов: ")
    print(" g^(n_1):", ans["g_n1_order"])
    print(" g^(n_2):", ans["g_n2_order"])
    print(" g^(n_3):", ans["g_n3_order"])
    print("Порядки циклических подгрупп, порождаемых элементами: ")
    print(" g^(n_1):", ans["subgroup_n1_order"])
    print(" g^(n_2):", ans["subgroup_n2_order"])
    print(" g^(n_3):", ans["subgroup_n3_order"])