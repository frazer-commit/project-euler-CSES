def main(n):
    luckies = list(range(1, n*2, 2))

    i = 1
    while len(luckies) > i:
        spacing = luckies[i]
        
        if spacing > n:
            if luckies[i-1] == n:
                print(luckies[i-2], spacing)
            else:
                print(luckies[i-1], spacing)
            return

        i2 = spacing - 1
        while i2 < len(luckies):
            luckies.pop(i2)
            i2 += spacing - 1

        i += 1

if __name__ == "__main__":
    main(int(input()))
