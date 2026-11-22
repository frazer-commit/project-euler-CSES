import math

FACTORIALS = {i: math.factorial(i) for i in range(0, 10)}

def fact_sum(n):
    total = 0

    while n != 0:
        total += FACTORIALS[n % 10]
        n //= 10

    return total

def solve():
    i = 3
    big_total = 0

    while i <= 2_309_170: # Result of 9!x = 10**x
        if fact_sum(i) == i:
            big_total += i

        i += 1

    return big_total

if __name__ == "__main__":
    print(solve())
