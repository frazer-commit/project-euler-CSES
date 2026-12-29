"""
i hate this
"""

def main(n):
    if n < 9:
        return n + 1
    elif n == 9:
        return 11

    str_n = str(n)

    first_half = str_n[:len(str_n) // 2]
    second_half = str_n[len(str_n) - len(str_n) // 2:]

    print(first_half, second_half)

    if int(first_half[::-1]) > int(second_half):
        pass
    else:
        n += 10**(len(str_n) // 2)
        print(n)

    str_n = str(n)
    return str_n[:len(str_n) - len(str_n) // 2] + str_n[:len(str_n) // 2][::-1]

print(main(int(input())))
