import random
from itertools import permutations

def solve_sigma_power_eq(N: int) -> dict:
    m = 4 + (N % 5)
    n = 2 + (N % 10)
    
    target = list(range(2, m + 1))  # Начинаем с 2
    target[m-2] = 1  # Последний элемент цикла переходит в 1
    if m > len(target):
        target.append(m)  # Добавляем m, если нужно
    
    # Все перестановки S_m
    all_permutations = list(permutations(range(1, m + 1)))
    
    # Степень перестановки
    def permutation_power(perm, power):
        result = list(perm)
        for _ in range(power - 1):
            result = [result[i - 1] for i in perm]
        return tuple(result)
    
    # Проверка совпадения с целевой перестановкой
    def matches_target(perm):
        return tuple(perm) == tuple(target)
    
    # Находим решения
    solutions = []
    for perm in all_permutations:
        powered = permutation_power(perm, n)
        if matches_target(powered):
            solutions.append(perm)
    
    # Случайные решения
    random_solutions = []
    if len(solutions) >= 3:
        random_solutions = random.sample(solutions, 3)
    else:
        random_solutions = solutions
    
    return {
        'solutions': solutions,
        'solutions_count': len(solutions),
        'random_solutions': random_solutions
    }

if __name__ == "__main__":
    ISU = 505098
    N = ISU % 20
    ans = solve_sigma_power_eq(N)
    print("Количество решений:", ans["solutions_count"])
    print("Случайные решения:", ans["random_solutions"])