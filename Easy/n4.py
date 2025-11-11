from typing import List, Tuple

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

def twin_primes_analysis(limit_pairs: int = 1000)-> Tuple[List[Tuple[int, int]], List[float]]:
    twin_prime_pairs: List[tuple[int, int]] = []
    
    primes = _get_primes(0, 1e6)
    current_index = 0
    twin_primes_counter = 0
    prime_twins_frequencies = []
    while (len(twin_prime_pairs) < limit_pairs):
        if (primes[current_index] + 2 == primes[current_index + 1]):
            twin_prime_pairs.append( (primes[current_index], primes[current_index + 1]) )
            twin_primes_counter += 1
            prime_twins_frequencies.append(twin_primes_counter / current_index + 1)
        current_index += 1
    
    return (twin_prime_pairs, prime_twins_frequencies)

if __name__ == "__main__":
    twin_prime_pairs, prime_twins_frequencies = twin_primes_analysis(limit_pairs=1000)
    print(f"twin_prime_pairs({len(twin_prime_pairs)}):\n{twin_prime_pairs}\nprime_twins_frequencies({len(prime_twins_frequencies)}):\n{prime_twins_frequencies}")