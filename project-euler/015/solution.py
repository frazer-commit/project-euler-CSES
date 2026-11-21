import math

"""
Pretty clever question
"""

def solve():
    n = 20

    solution = math.comb(n*2, n)
    print(solution)

if __name__ == "__main__":
    solve()
