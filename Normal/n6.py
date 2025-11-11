def order_of_sr(N: int) -> int:
    psr = [(29, 5, 59), (31, 4, 60), (37, 3, 38), (23, 17, 45), (19, 15, 44)]
    p, s, r = psr[N % 5]
    
    # Вычисляем s^r % p
    sr = pow(s, r, p)
    
    # Порядок элемента a в Z_p^* делит p-1 (тут a = sr для удобства записи шпаралки)
    order = p - 1  # максимальный возможный порядок
    
    # Ищем минимальный делитель d числа p-1 такой, что a^d сравнимо с 1 mod p
    for d in range(1, p):
        if (p - 1) % d == 0:  # d должен делить p-1
            if pow(sr, d, p) == 1:
                order = d
                break

    return order

if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    print("Порядок s^r =", order_of_sr(N))