import math

def generate(n, i):
    i -= 1
    
    while True:
        size = math.floor(math.log(n, 10)) + 1

        if size > i:
            return str(n)[i]

        i -= size
        n += 1

print(generate(999, 11))




