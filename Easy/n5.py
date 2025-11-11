from typing import Dict, List
from sympy import factorint

def _factorial(number: int) -> int:
    result: int = 1
    for i in range(1, number + 1):
        result *= i
    return result

def factorial_plus_one_factors() -> Dict[int, Dict[int, int]]:

    result: Dict[int, Dict[int, int]] = dict()

    for n in range(2, 51):
        number = _factorial(n) + 1
        prime_multiplicators_powers: Dict[int, int] = factorint(number)
        result[n] = prime_multiplicators_powers

    return result

if __name__ == "__main__":
    result: Dict[int, Dict[int, int]] = factorial_plus_one_factors()
    print(f"result:\n{ '\n'.join( [str(result[key]) for key in result.keys()] ) }")