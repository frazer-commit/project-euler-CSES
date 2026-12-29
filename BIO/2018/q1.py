import math
import time

"""
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
STUPID BASE 2
"""


def main(i_rate, r_rate):
    i_rate /= 100
    i_rate += 1

    r_rate /= 100

    debt = 100
    total = 0

    while debt != 0:
        debt *= i_rate

        if r_rate*debt < 50:
            to_repay = 50
        else:
            to_repay = r_rate*debt

        if debt < to_repay:
            to_repay = debt

        to_repay = math.ceil(to_repay*100) / 100

        total += to_repay
        debt -= to_repay
        print(to_repay, debt)
        time.sleep(1)
    
    total = int(total*1000) / 1000
    total = math.ceil(total*100) / 100

    return total
        
print(main(*[int(n) for n in input().split()]))
