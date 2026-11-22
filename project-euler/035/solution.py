from collections import deque
import math

def find_primes_up_to(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    for p in range(2, int(math.sqrt(n)) + 1):
        if is_prime[p]:
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False

    return {i for i, prime in enumerate(is_prime) if prime}

def solve():
    cyclics = 0

    PRIMES = find_primes_up_to(1_000_000)

    to_do = PRIMES.copy()

    while len(to_do) != 0:
        prime = deque(str(to_do.pop()))

        valid = True
        perms = {int("".join(prime))}

        for _ in range(len(prime) - 1):
            prime.rotate(1)
            
            if int("".join(prime)) not in PRIMES:
                valid = False
            
            perms.add(int("".join(prime)))

        if valid:
            cyclics += len(perms)
        
        to_do -= set(perms)

    return cyclics

if __name__ == "__main__":
    print(solve())

