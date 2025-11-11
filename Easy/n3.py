from typing import List, Dict

def _is_prime(number: int) -> bool:

    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    
    for i in range(3, int(number**0.5) + 1, 2):
        if number % i == 0:
            return False
    return True

def _generate_two_digits_numbers(second_number: int, limit: int) -> List[int]:

    numbers = []
    
    def _generate(current: int) -> None:
        if current > limit:
            return
        if current > 0:
            numbers.append(current)
        _generate(current * 10 + 1)
        _generate(current * 10 + second_number)
    
    _generate(0)

    return sorted(numbers)

def primes_with_two_digits() -> Dict[str, List[int]]:

    two_digits_primes: Dict[str, List[int]] = {
        "13": [],
        "15": [],
        "17": [],
        "19": []
    }

    for second_number in (3, 5, 7, 9):
        for current in _generate_two_digits_numbers(second_number=second_number, limit=1e10):
            if len(two_digits_primes[f"1{second_number}"]) == 100:
                break
            if not _is_prime(current):
                continue
            two_digits_primes[f"1{second_number}"].append(current)
    
    return two_digits_primes

if __name__ == "__main__":
    two_digits_primes = primes_with_two_digits()
    for second_number in (3, 5, 7, 9):
        current_numbers_group = two_digits_primes[f"1{second_number}"]
        print(f"1{second_number} (frequency: {100 / current_numbers_group[-1]}):\n{current_numbers_group}")