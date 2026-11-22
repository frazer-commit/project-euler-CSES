import math
import time

def self_pow(n, digits = 10):
    result = 1

    binary = bin(n)[2:][::-1]

    for d in binary:
        if d == "1":
            result *= n
            result %= 10**digits

        n *= n
        n %= 10**digits

    return result
        
def solve():
    total = 0
    for i in range(1, 1001):
        total += self_pow(i)
        total %= 10**10

    print(total)

if __name__ == "__main__":
    start = time.time()
    solve()
    elapsed = time.time() - start
    print(f"{elapsed*1000}ms")
