def check(n):
    b10 = str(n) == str(n)[::-1]
    b2 = bin(n)[2:] == bin(n)[2:][::-1]

    if b10 and b2:
        return True

    return False

def solve():
    t = sum([1, 3, 5, 7, 9])
    for i in range(33, 30303*33, 33):
        print(i)
        t += check(i) * i

    print(t)

if __name__ == "__main__":
    solve()

