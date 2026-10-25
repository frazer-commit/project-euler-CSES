import math

def sqrt_factors(product):
    factor = math.ceil(math.sqrt(product / 2))

    upperBound = math.foor(math.sqrt(product))

    found = False

    while not found:
        if factor > upper_bound:
            raise Exception("Invalid Pythagorean triplet")
        elif product % factor == 0:
            found = True
        else:
            factor += 1

    pair = (product / factor, factor)
    return pair
    
def solve():
    perimeter = 1000
    pair = sqrt_factors(product // 2)


