def order_and_primitivity_of_t(N: int) -> dict:
    pt = [(29, 9), (31, 8), (37, 7), (23, 12), (19, 14)]
    p, t = pt[N % 5]

    # Находим порядок элемента t в Z_p^*
    # Порядок элемента a в Z_p^* делит p-1
    order = p - 1  # максимальный возможный порядок
    
    # Ищем минимальный делитель d числа p-1 такой, что t^d сравнимо с 1 mod p
    for d in range(1, p):
        if (p - 1) % d == 0:  # d должен делить p-1
            if pow(t, d, p) == 1:
                order = d
                break
    
    # Проверяем, является ли t образующим
    # t является образующим, если его порядок равен p-1
    is_primitive = True if order == p - 1 else False
    
    result = {
        'order': order,
        'is_primitive': is_primitive
    }

    return result

# Пример использования
if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    ans = order_and_primitivity_of_t(N)
    print("Порядок:", ans['order'])
    print("Образующий:", ("да" if ans["is_primitive"] else "нет"))