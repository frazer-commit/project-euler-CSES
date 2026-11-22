import math

def solve():
    return sum(int(i) for i in list(str(math.factorial(100))))

if __name__ == "__main__":
    print(solve())
