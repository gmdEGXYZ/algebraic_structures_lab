import math

def generators_of_Zm_star(N: int) -> list:
    m = 4 + (N % 5)
    
    # Мультипликативная группа Z_m^*
    Zm_star = [a for a in range(1, m) if math.gcd(a, m) == 1]
    group_order = len(Zm_star)
    
    # Находим все образующие
    generators = []
    for element in Zm_star:
        # Проверяем, является ли элемент образующим
        # Элемент является образующим, если его порядок равен порядку группы
        order = 1
        current = element
        while current != 1:
            order += 1
            current = (current * element) % m

            if order > group_order:  # чтобы не улетело
                break
        
        if order == group_order:
            generators.append(element)
    
    return generators

# Пример использования
if __name__ == "__main__":
    ISU = 505096
    N = ISU % 20
    print("Образующие:", generators_of_Zm_star(N))