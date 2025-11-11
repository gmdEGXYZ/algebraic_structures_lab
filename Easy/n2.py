from typing import List

def _rev(number: int) -> int:
    return int(str(number)[::-1])

def _is_palindrome(number: int) -> bool:
    return number == _rev(number)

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

def palindromic_cubes_and_palindromic_primes()-> tuple[List[int], List[int]]:

    palindromic_cubes: List[int] = []
    palindromic_primes: List[int] = []

    for number in range(int(1e5)):
        if _is_palindrome(number) and _is_palindrome(number ** 3):
            palindromic_cubes.append(number)
    
    for prime_number in _get_primes(0, 1e4):
        if _is_palindrome(prime_number):
            palindromic_primes.append(prime_number)

    return (palindromic_cubes, palindromic_primes)

if __name__ == "__main__":
    palindromic_cubes, palindromic_primes = palindromic_cubes_and_palindromic_primes()
    print(f"{palindromic_cubes}\n{palindromic_primes}")