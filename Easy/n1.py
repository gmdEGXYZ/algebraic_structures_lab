from typing import List

def _rev(number: int) -> int:
    return int(str(number)[::-1])

def _is_palindrome(number: int) -> bool:
    return number == _rev(number)

def _get_next_circular_permutation(number: str) -> str:
    return number[-1] + number[:-1]

def _get_all_circular_permutations(number: int) -> list[int]:
    permutations = []
    number = str(number)
    current = number
    for _ in range(len(number)):
        current = _get_next_circular_permutation(current)
        permutations.append(int(current))
    return permutations

def _get_primes(a: int, b: int) -> list[int]:

    if b < 2:
        return []
    
    sieve = [True] * int(b + 1)
    sieve[0] = sieve[1] = False
    
    for i in range(2, int(b**0.5) + 1):
        if not sieve[i]:
            continue
        for j in range(i * i, int(b + 1), i):
            sieve[j] = False
    
    primes = [i for i in range(a, int(b + 1)) if sieve[i]]
    return primes

def palindromic_squares_and_circular_primes() -> tuple[List[int], List[int]]:

    palindromic_squares: List[int] = []
    circular_primes: List[int] = []

    for number in range(1e5):
        if _is_palindrome(number) and _is_palindrome(number ** 2):
            palindromic_squares.append(number)
    
    primes = _get_primes(0, 1e6 - 1)
    for prime_number in primes:
        if all( (i in primes) for i in _get_all_circular_permutations(prime_number) ):
            circular_primes.append(prime_number)
    
    return (palindromic_squares, circular_primes)

if __name__ == "__main__":
    palindromic_squares, circular_primes = palindromic_squares_and_circular_primes()
    print(f"{palindromic_squares}\n{circular_primes}")