def find_all_roots_of_polynomials(N: int) -> tuple[list[int], list[int]]:

    poly1_degree = 9 # Полином 9 степени
    coefficients1 = []
    for i in range(poly1_degree):
        a_i = (i + N) % 4
        coefficients1.append(a_i) # Находим коэфициенты по формуле из таблички
    
    poly2_degree = 6 # Полином 6 степени
    coefficients2 = []
    for i in range(poly2_degree + 1):
        b_i = (i + N) % 7
        coefficients2.append(b_i) # Находим коэфициенты по формуле из таблички
    
    # Первый полином (ищем корни в F_4)
    roots_F4 = []
    for x in range(4):
        value = 0
        # Считаем значение при текущем x
        for i in range(poly1_degree):
            term = (coefficients1[i] * pow(x, i, 4)) % 4 # Тут всё по модулю 4 потому что в F_4 четыре элемента
            value = (value + term) % 4

        value = (value + pow(x, 9, 4)) % 4 # Не забыть x^9
        
        if value == 0:
            roots_F4.append(x)
    
    # Первый полином (ищем корни в F_7)
    roots_F7 = []
    for x in range(7):
        value = 0
        # Считаем значение при текущем x
        for i in range(poly2_degree + 1):
            term = (coefficients2[i] * pow(x, i, 7)) % 7 # Тут всё по модулю 7 потому что в F_7 семь элементов
            value = (value + term) % 7
        
        if value == 0:
            roots_F7.append(x)
    
    return (roots_F4, roots_F7)

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    ans = find_all_roots_of_polynomials(N)
    print("Корни первоо полинома:", ans[0])
    print("Корни второго полинома:", ans[1])