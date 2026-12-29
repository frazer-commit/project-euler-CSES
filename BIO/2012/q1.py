import math

def main(n):
    product = ((n+1) % 2) + 1

    while n % 2 == 0:
        n //= 2

    divisor = 3
    while divisor <= math.sqrt(n):
        done = False

        while n % divisor == 0:
            if not done:
                product *= divisor
                done = True

            n //= divisor

        divisor += 2

    product *= n
    print(product)

if __name__ == "__main__":
    main(int(input()))
