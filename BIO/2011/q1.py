import math

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def main(l1, l2, n):
    n = int(n) % 84

    if n == 1:
        print(l1)
        return
    if n == 2:
        print(l2)
        return
    
    phi = (1 + math.sqrt(5)) / 2
    psi = (1 - math.sqrt(5)) / 2

    index1 = (phi**(n-2) - psi**(n-2)) / math.sqrt(5)
    index2 = (phi**(n-1) - psi**(n-1)) / math.sqrt(5)

    result = (ALPHABET.index(l1) + 1) * index1
    result += (ALPHABET.index(l2) + 1) * index2

    result -= 1
    result %= 26

    result = int(result)
    print(ALPHABET[result])

if __name__ == "__main__":
    main(*input().split())
