import math
# theres a whole O(1) modulus solution but its a pain so yeah i didnt do it
# well this is technically still O(1) since it can loop up to 1440 times but i digress

def main(a, b):
    a %= 1440
    b %= 1440

    clock1 = a + 60
    clock2 = b + 60

    while clock1 != clock2:
        clock1 += a + 60
        clock2 += b + 60

        clock1 %= 1440
        clock2 %= 1440

    print(f"{clock1 // 60:02d}:{clock1 % 60:02d}")

if __name__ == "__main__":
    main(*(int(n) for n in input().split()))
