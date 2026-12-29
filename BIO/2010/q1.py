def check(n1, n2):
    n1_digits = list(str(n1))

    for digit in list(n2):
        if digit not in n1_digits:
            return False

        n1_digits.pop(n1_digits.index(digit))

    return True

def main(n1):
    valid = []

    for i in range(2, 10):
        n2 = str(n1*i)

        if len(n2) > len(str(n1)):
            continue

        if check(n1, n2):
            valid.append(str(i))

    if len(valid) == 0:
        print("NO")
    else:
        print(" ".join(valid))

if __name__ == "__main__":
    main(int(input()))



